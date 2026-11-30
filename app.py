
from flask import Flask, jsonify
import os

app = Flask(__name__)


@app.route("/")
def home():
    return """
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport"
              content="width=device-width, initial-scale=1.0">

        <title>Render Deployment Demo</title>

        <style>
            * {
                margin: 0;
                padding: 0;
                box-sizing: border-box;
            }

            body {
                font-family: 'Segoe UI', Arial, sans-serif;
                min-height: 100vh;
                display: flex;
                justify-content: center;
                align-items: center;
                padding: 24px;
                background: linear-gradient(
                    135deg,
                    #faf8ec,
                    #fff8ef,
                    #f9edf3
                );
            }

            .card {
                background: white;
                width: 100%;
                max-width: 550px;
                padding: 45px 35px;
                border-radius: 12px;
                border: 1px solid #e5e7eb;
                text-align: center;
                box-shadow: 0 25px 50px rgba(0, 0, 0, 0.12);
                animation: fadeIn 0.8s ease;
            }

            .logo {
                width: 65px;
                height: 65px;
                margin: 0 auto 20px;
                border-radius: 50%;
                background: linear-gradient(
                    135deg, #ffb17e, #bd87d8
                );
                display: flex;
                justify-content: center;
                align-items: center;
                color: white;
                font-size: 35px;
            }

            h1 {
                font-size: clamp(32px, 6vw, 48px);
                font-weight: 700;
                letter-spacing: -1.5px;
                margin-bottom: 18px;
                background: linear-gradient(
                    90deg, #e66e65, #a34cce, #e66e65
                );
                -webkit-background-clip: text;
                background-clip: text;
                color: transparent;
            }

            .description {
                color: #777;
                font-size: 16px;
                line-height: 1.8;
                margin-bottom: 30px;
            }

            .buttons {
                display: flex;
                justify-content: center;
                flex-wrap: wrap;
                gap: 14px;
            }

            .btn {
                display: inline-block;
                padding: 12px 24px;
                border-radius: 6px;
                text-decoration: none;
                font-family: inherit;
                font-size: 14px;
                font-weight: 600;
                cursor: pointer;
                transition: all 0.25s ease;
            }

            .btn-primary {
                background: #f98019;
                color: white;
                border: 1px solid #f98019;
                box-shadow: 0 4px 10px rgba(249, 128, 25, 0.2);
            }

            .btn-primary:hover {
                background: #e66d0c;
                transform: translateY(-3px);
            }

            .btn-secondary {
                background: #faf8f2;
                color: #444;
                border: 1px solid #e5e7eb;
            }

            .btn-secondary:hover {
                background: #f0ede5;
                transform: translateY(-3px);
            }

            .features {
                display: flex;
                justify-content: center;
                flex-wrap: wrap;
                gap: 22px;
                margin-top: 35px;
                font-size: 12px;
                color: #777;
            }

            .dot {
                display: inline-block;
                width: 7px;
                height: 7px;
                border-radius: 50%;
                margin-right: 5px;
            }

            .green {
                background: #39ad78;
            }

            .purple {
                background: #ae83d0;
            }

            .blue {
                background: #79b9cc;
            }

            .details {
                margin-top: 24px;
                padding: 15px;
                background: #faf8f5;
                border-radius: 8px;
                color: #666;
                font-size: 14px;
                line-height: 1.8;
            }

            @keyframes fadeIn {
                from {
                    opacity: 0;
                    transform: translateY(15px);
                }
                to {
                    opacity: 1;
                    transform: translateY(0);
                }
            }

            @media (prefers-reduced-motion: reduce) {
                .card {
                    animation: none;
                }
                .btn {
                    transition: none;
                }
            }

            @media (max-width: 480px) {
                .card {
                    padding: 35px 20px;
                }

                .features {
                    gap: 12px;
                }
            }
        </style>
    </head>

    <body>

        <main class="card">

            <div class="logo" aria-hidden="true">✧</div>

            <h1>Hello, World!</h1>

            <p class="description">
                Welcome to our Python Flask application.
                <br>
                A simple demonstration of cloud deployment
                using GitHub and Render.
            </p>

            <div class="buttons">

                <a href="/health" class="btn btn-primary">
                    Check Health
                </a>

                <button class="btn btn-secondary"
                        onclick="toggleDetails()"
                        id="learn-button"
                        aria-expanded="false"
                        aria-controls="details">
                    Learn More
                </button>

            </div>

            <div class="details" id="details" hidden>
                This application is built using Python and Flask.
                GitHub manages the source code, while Render
                provides cloud hosting and Gunicorn runs the
                production web server.
            </div>

            <div class="features">

                <span>
                    <i class="dot green"></i>
                    Server Running
                </span>

                <span>
                    <i class="dot purple"></i>
                    Python Flask
                </span>

                <span>
                    <i class="dot blue"></i>
                    Render Ready
                </span>

            </div>

        </main>

        <script>
            function toggleDetails() {
                const details = document.getElementById("details");
                const button = document.getElementById("learn-button");
                details.hidden = !details.hidden;
                button.setAttribute("aria-expanded", !details.hidden);
            }
        </script>

    </body>
    </html>
    """


@app.route("/health")
def health():
    return jsonify({
        "status": "healthy",
        "message": "Application is running successfully!"
    })


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
