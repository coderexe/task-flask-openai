# API
## Messages
curl -X POST http://127.0.0.1:5000/api/chat \
     -H "Content-Type: application/json" \
     -d '{"input_text": "Hello world"}'
## History
curl http://127.0.0.1:5000/api/history
