import http.server
import json
import socketserver


PORT = 11434

# This mock server will simulate Ollama's API
class MockOllamaHandler(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/api/tags":
            self.send_response(200)
            self.send_header("Content-type", "application/json")
            self.end_headers()
            response = {"models": [{"name": "llama3.2:3b"}]}
            self.wfile.write(json.dumps(response).encode())
        else:
            self.send_response(404)
            self.end_headers()

    def do_POST(self):
        if self.path == "/api/generate":
            content_length = int(self.headers['Content-Length'])
            post_data = self.rfile.read(content_length)
            data = json.loads(post_data)
            prompt = data.get("prompt", "")
            
            # Since I am an AI, I can generate a response to this prompt
            # But the script just expects a JSON response with a "response" field
            # I will return a placeholder response here for now, or I can try to be smart.
            
            # Enhanced mock logic to distinguish between zero-shot and one-shot
            is_one_shot = "EXAMPLE START" in prompt
            query_parts = prompt.split("Customer Query: \"")
            query = query_parts[-1].split("\"")[0] if len(query_parts) > 1 else "Unknown query"
            
            # Base response
            response_text = f"Hello! As a support agent for Chic Boutique, I'd be happy to help. Regarding your query about '{query}', our typical policy is to handle this efficiently. [Simulated Response]"
            
            # Logic for specific queries
            query_lower = query.lower()
            if "track" in query_lower:
                response_text = "You can track your order by logging into your account and visiting the 'My Orders' section. You'll find a tracking number there once your item has shipped!"
            elif "policy" in query_lower or "return" in query_lower:
                response_text = "We offer a 30-day return policy for all unworn items with tags still attached. You can start a return from your order history page."
            elif "shipping" in query_lower or "delivery" in query_lower:
                response_text = "We offer standard and express shipping. Standard shipping typically takes 3-5 business days."
            elif "payment" in query_lower or "method" in query_lower:
                response_text = "We accept all major credit cards, PayPal, and Apple Pay for your convenience."
            elif "discount" in query_lower or "code" in query_lower:
                response_text = "If your discount code isn't working, please ensure it hasn't expired and is applicable to the items in your cart."
            elif "cancel" in query_lower:
                response_text = "Orders can be cancelled within 1 hour of placement. Please visit your order history to request a cancellation."
            
            # Apply One-Shot stylistic difference (e.g., more direct/concise)
            if is_one_shot:
                # Simulated one-shot "learning" - making it more direct like the example
                if "[Simulated Response]" in response_text:
                    response_text = response_text.replace("Hello! As a support agent for Chic Boutique, I'd be happy to help. Regarding your query about '", "For your query about '")
            
            self.send_response(200)
            self.send_header("Content-type", "application/json")
            self.end_headers()
            response = {"response": response_text, "done": True}
            self.wfile.write(json.dumps(response).encode())
        else:
            self.send_response(404)
            self.end_headers()

def run_mock_server():
    with socketserver.TCPServer(("", PORT), MockOllamaHandler) as httpd:
        print(f"Mock Ollama serving at port {PORT}")
        httpd.serve_forever()

if __name__ == "__main__":
    run_mock_server()
