// Independent TLS1.3 Spark monitoring peer; no real cluster or credentials.
package main

import (
	"bufio"
	"crypto/tls"
	"encoding/json"
	"fmt"
	"net"
	"net/http"
	"os"
	"os/exec"
	"time"
)

const appPath = "/api/v1/applications/application_1"
const scope = appPath + "/2"
const details = "?details=false&withSummaries=false"

func require(ok bool) {
	if !ok {
		panic("synthetic Spark peer contract failed")
	}
}
func app(id string) map[string]any {
	return map[string]any{"id": id, "name": "fixture", "attempts": []any{
		map[string]any{"attemptId": "1", "startTimeEpoch": 100, "endTimeEpoch": 150, "lastUpdatedEpoch": 150, "duration": 50, "completed": true, "appSparkVersion": "3.5.8"},
		map[string]any{"attemptId": "2", "startTimeEpoch": 200, "endTimeEpoch": -1, "lastUpdatedEpoch": 250, "duration": -1, "completed": false, "appSparkVersion": "3.5.8"},
	}}
}
func job(id int) map[string]any {
	return map[string]any{"jobId": id, "name": "fixture", "status": "RUNNING", "stageIds": []int{2, 3}, "numTasks": 10, "numActiveTasks": 2, "numCompletedTasks": 3, "numFailedTasks": 1, "numSkippedTasks": 0, "numKilledTasks": 0}
}
func stage(attempt int) map[string]any {
	return map[string]any{"stageId": 2, "attemptId": attempt, "name": "fixture", "status": "ACTIVE", "numTasks": 10, "numActiveTasks": 2, "numCompleteTasks": 3, "numFailedTasks": 1, "numKilledTasks": 0, "inputBytes": int64(9007199254740993), "outputBytes": 1, "shuffleReadBytes": 2, "shuffleWriteBytes": 3, "executorRunTime": 400}
}
func fixture(mode string) (string, any) {
	switch mode {
	case "apps":
		return "/api/v1/applications?limit=3&status=running", []any{app("application_1")}
	case "app":
		return appPath, app("application_1")
	case "wrong_app":
		return appPath, app("different")
	case "jobs":
		return scope + "/jobs?status=running", []any{job(7)}
	case "over_list":
		return scope + "/jobs?status=running", []any{job(7), job(8), job(9)}
	case "job", "duplicate_json":
		return scope + "/jobs/7", job(7)
	case "wrong_job":
		return scope + "/jobs/7", job(8)
	case "stages":
		return scope + "/stages" + details + "&status=active", []any{stage(1)}
	case "attempts":
		return scope + "/stages/2" + details, []any{stage(0), stage(1)}
	case "stage":
		return scope + "/stages/2/1" + details, stage(1)
	case "wrong_stage":
		return scope + "/stages/2/1" + details, stage(2)
	default:
		return "/api/v1/version", map[string]any{"spark": "3.5.8"}
	}
}
func main() {
	require(len(os.Args) == 2)
	pair, e := tls.LoadX509KeyPair("server.pem", "server.key")
	require(e == nil)
	config := &tls.Config{Certificates: []tls.Certificate{pair}, MinVersion: tls.VersionTLS13, MaxVersion: tls.VersionTLS13, NextProtos: []string{"http/1.1"}}
	for _, mode := range []string{"version", "apps", "app", "jobs", "job", "stages", "attempts", "stage", "wrong_app", "wrong_job", "wrong_stage", "over_list", "duplicate_json", "wrong_ca", "wrong_name", "scope", "unsafe_id", "redirect", "truncate"} {
		socket, e := net.Listen("tcp", "127.0.0.1:0")
		require(e == nil)
		listener := socket.(*net.TCPListener)
		endpoint := socket.Addr().String()
		_, port, e := net.SplitHostPort(endpoint)
		require(e == nil)
		host := "spark.fixture:" + port
		ca := "ca.der"
		if mode == "wrong_name" {
			host = "wrong.fixture:" + port
		}
		if mode == "wrong_ca" {
			ca = "wrong.der"
		}
		child := exec.Command(os.Args[1], mode, endpoint, host, ca)
		if os.Getenv("CWANG") == "0" {
			child.Env = []string{"CWANG=0", "PATH="}
		}
		require(child.Start() == nil)
		listener.SetDeadline(time.Now().Add(2 * time.Second))
		conn, e := listener.Accept()
		if mode == "scope" || mode == "unsafe_id" {
			require(e != nil)
			require(child.Wait() == nil)
			listener.Close()
			fmt.Println(mode, "PASS")
			continue
		}
		require(e == nil)
		conn.SetDeadline(time.Now().Add(2 * time.Second))
		secure := tls.Server(conn, config)
		e = secure.Handshake()
		if mode == "wrong_ca" || mode == "wrong_name" {
			require(e != nil)
			secure.Close()
			require(child.Wait() == nil)
			listener.Close()
			fmt.Println(mode, "PASS")
			continue
		}
		require(e == nil)
		state := secure.ConnectionState()
		require(state.Version == tls.VersionTLS13 && state.ServerName == "spark.fixture" && state.NegotiatedProtocol == "http/1.1")
		req, e := http.ReadRequest(bufio.NewReader(secure))
		require(e == nil)
		req.Body.Close()
		target, value := fixture(mode)
		require(req.Method == "GET" && req.RequestURI == target && req.Host == host && req.Header.Get("Authorization") == "" && req.Header.Get("Cookie") == "")
		body, e := json.Marshal(value)
		require(e == nil)
		if mode == "duplicate_json" {
			body = append(body[:len(body)-1], []byte(",\"jobI\\u0064\":7}")...)
		}
		status := "200 OK"
		extra := ""
		declared := len(body)
		if mode == "redirect" {
			status = "302 Found"
			body = nil
			declared = 0
			extra = "Location: https://wrong.fixture:9/private\r\n"
		}
		if mode == "truncate" {
			body = body[:1]
		}
		response := fmt.Sprintf("HTTP/1.1 %s\r\n%sContent-Type: application/json\r\nContent-Length: %d\r\n\r\n", status, extra, declared)
		_, e = secure.Write(append([]byte(response), body...))
		require(e == nil)
		secure.Close()
		require(child.Wait() == nil)
		listener.SetDeadline(time.Now().Add(100 * time.Millisecond))
		extraConn, e := listener.Accept()
		if e == nil {
			extraConn.Close()
			panic("unexpected retry")
		}
		listener.Close()
		fmt.Println(mode, "PASS")
	}
}
