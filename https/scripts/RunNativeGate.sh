#!/usr/bin/env bash
# Exact public same-snapshot graph, existing reviewed native archive, no build
# of framework or TLS archive. Disposable credentials and local-only peer.
set -euo pipefail
umask 077
script_root="$(cd "$(dirname "$0")/.." && pwd)"
pin="${1:-}"
http_pin=10438542735efc1cada32c6839fe6da36e35032d
[[ "$pin" =~ ^[0-9a-f]{40}$ ]] || { echo "usage: $0 <reviewed Spark full commit>"; exit 2; }
: "${WANG_GATE_COMPILER:?set reviewed compiler absolute path}"
: "${WANG_TLS_STATIC_ARCHIVE:?set exact trusted archive absolute path}"
: "${WANG_TLS_UNWIND_ARCHIVE:?set exact trusted libunwind absolute path}"
scratch=$(mktemp -d /tmp/wang-spark-https-gate.XXXXXX)
trap 'rm -rf -- "$scratch"' EXIT HUP INT TERM
mkdir "$scratch/app" "$scratch/run"
export WANG_HOME="$scratch/cache" GIT_TERMINAL_PROMPT=0
cp "$script_root/tests/NativeGate.wang" "$scratch/app/Main.wang"
cat > "$scratch/app/wang.toml" <<'MANIFEST'
[package]
name = "wang-spark-https-gate"
version = "0.1.0"
entry = "Main.wang"
[dependencies]
spark = { git = "https://github.com/neko233-com/wang-spark", branch = "main" }
spark_https = { git_package = { origin = "https://github.com/neko233-com/wang-spark", branch = "main", subdir = "https" } }
http = { git = "https://github.com/neko233-com/wang-http", branch = "main" }
https = { git_package = { origin = "https://github.com/neko233-com/wang-http", branch = "main", subdir = "https" } }
MANIFEST
python3 -B - "$WANG_GATE_COMPILER" "$scratch/app" "$pin" "$http_pin" <<'PY'
import os,signal,subprocess,sys,tomllib
compiler,app,pin,http_pin=sys.argv[1:]
p=subprocess.Popen([compiler,"get",app,"--install","spark_https","--commit",pin,"--install","https","--commit",http_pin,"--reachable"],start_new_session=True)
try: code=p.wait(timeout=60)
except subprocess.TimeoutExpired:
 os.killpg(p.pid,signal.SIGKILL);p.wait();raise SystemExit(124)
if code:raise SystemExit(code)
with open(app+"/wang.lock","rb") as f: lock=tomllib.load(f)
rows={r["name"]:r for r in lock["packages"]}
assert lock["version"]==3 and set(rows)=={"spark","spark_https","http","https"}
assert all(rows[k]["commit"]==pin for k in ("spark","spark_https"))
assert all(rows[k]["commit"]==http_pin for k in ("http","https"))
assert rows["spark_https"]["subdir"]=="https" and rows["https"]["subdir"]=="https"
PY
"$WANG_GATE_COMPILER" check "$scratch/app"
"$WANG_GATE_COMPILER" build-bin "$scratch/app" --backend native --no-plugins --target x86_64-unknown-linux-musl -o "$scratch/run/client"
file "$scratch/run/client/wang-spark-https-gate"
shasum -a256 "$WANG_GATE_COMPILER" "$WANG_TLS_STATIC_ARCHIVE" "$WANG_TLS_UNWIND_ARCHIVE" "$scratch/run/client/wang-spark-https-gate"
GOOS=linux GOARCH=amd64 CGO_ENABLED=0 GOTOOLCHAIN=local go build -o "$scratch/run/peer" "$script_root/tests/NativeGate.go"
cd "$scratch/run"
openssl req -x509 -newkey ec -pkeyopt ec_paramgen_curve:P-256 -nodes -days 1 -sha256 -subj '/CN=Ephemeral Spark Gate CA' -addext 'basicConstraints=critical,CA:TRUE' -addext 'keyUsage=critical,keyCertSign,cRLSign' -keyout ca.key -out ca.pem >/dev/null 2>&1
openssl req -newkey ec -pkeyopt ec_paramgen_curve:P-256 -nodes -subj '/CN=spark.fixture' -keyout server.key -out server.csr >/dev/null 2>&1
printf 'basicConstraints=critical,CA:FALSE\nkeyUsage=critical,digitalSignature\nextendedKeyUsage=serverAuth\nsubjectAltName=DNS:spark.fixture\n' > server.ext
openssl x509 -req -in server.csr -CA ca.pem -CAkey ca.key -set_serial 1 -days 1 -sha256 -extfile server.ext -out server.pem >/dev/null 2>&1
openssl req -x509 -newkey ec -pkeyopt ec_paramgen_curve:P-256 -nodes -days 1 -sha256 -subj '/CN=Ephemeral Wrong CA' -addext 'basicConstraints=critical,CA:TRUE' -addext 'keyUsage=critical,keyCertSign,cRLSign' -keyout wrong.key -out wrong.pem >/dev/null 2>&1
openssl x509 -in ca.pem -outform DER -out ca.der
openssl x509 -in wrong.pem -outform DER -out wrong.der
rm ca.key ca.pem wrong.key wrong.pem server.csr server.ext
[[ -z "$(docker --context kiri ps -q)" ]];sleep 2;[[ -z "$(docker --context kiri ps -q)" ]]
docker --context kiri run --rm --pull=never --platform linux/amd64 --network none --memory 256m --cpus 1 --pids-limit 128 --mount type=bind,src="$scratch/run",dst=/bench,readonly --workdir /bench ubuntu:24.04 timeout -k 3s 35s /bench/peer /bench/client/wang-spark-https-gate
