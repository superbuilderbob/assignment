curl -X POST \
--location https://mr-connection-14sbp2r2ihd.messaging.solace.cloud:9443/solace/assignment/rest \
-H "content-type: text/plain" \
-d "Hello World REST" \
-H "Content-Type: text/plain" \
-H "Solace-delivery-mode: direct" \
--user solace-cloud-client:i5cm0nc3g2ofs8eqsldhjeqom6 \
-w "%{http_code}"

curl -X POST \
--location https://mr-connection-14sbp2r2ihd.messaging.solace.cloud:9443/solace/assignment/rest \
-d "Requestor: This is my request" \
-H "Content-Type: text/plain" \
-H "Solace-delivery-mode: direct" \
--user solace-cloud-client:i5cm0nc3g2ofs8eqsldhjeqom6

curl -X POST \
--location https://sliver-jailbird-progress.ngrok-free.dev:443/rest/assignment \
-d "YIPEE" \
-H "Content-Type: text/plain"


curl -X POST \
--location http://localhost:10000/rest/assignment \
-d "YIPEE" \
-H "Content-Type: text/plain"

