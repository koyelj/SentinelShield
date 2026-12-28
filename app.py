
from flask import Flask, render_template, request
from werkzeug.middleware.proxy_fix import ProxyFix

from engine.detector import detect_attack
from engine.rate_limiter import check_rate_limit
from engine.ip_monitor import record_ip_activity, get_ip_activity

from database.db import (
    initialize_database,
    save_log,
    get_statistics,
    get_all_logs,
    get_attack_summary
)

app = Flask(__name__)

# Trust one reverse proxy (Render)
app.wsgi_app = ProxyFix(
    app.wsgi_app,
    x_for=1,
    x_proto=1,
    x_host=1
)

initialize_database()


@app.route("/", methods=["GET", "POST"])
def home():

    result = None
    user_input = ""

    if request.method == "POST":

        user_input = request.form.get("user_input", "").strip()
        source_ip = request.remote_addr or "Unknown"

        if user_input:

            allowed = check_rate_limit(source_ip)

            if not allowed:
                detected = ["Rate Limit Exceeded"]
                status = "BLOCKED"
                attack_type = "Rate Limit Exceeded"

            else:
                detected = detect_attack(user_input)

                status = "BLOCKED" if detected else "SAFE"
                attack_type = ", ".join(detected) if detected else "None"

            record_ip_activity(
                ip_address=source_ip,
                blocked=(status == "BLOCKED")
            )

            result = {
                "status": status,
                "attacks": detected
            }

            save_log(
                request_data=user_input,
                source_ip=source_ip,
                status=status,
                attack_type=attack_type
            )

    statistics = get_statistics()
    logs = get_all_logs()
    ip_activity = get_ip_activity()
    attack_summary = get_attack_summary()

    return render_template(
        "index.html",
        result=result,
        user_input=user_input,
        statistics=statistics,
        logs=logs,
        ip_activity=ip_activity,
        attack_summary=attack_summary
    )


if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
