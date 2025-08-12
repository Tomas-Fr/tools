from app import create_app

if __name__ == "__main__":
    app = create_app()
    print("🔒 CORS Tester running at: http://localhost:5000")
    print("📊 Access the tester at: http://localhost:5000/cors-tester")
    app.run(debug=True)