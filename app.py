from flask import Flask, render_template, request, redirect, url_for, jsonify

app = Flask(__name__)

# ---- Routes ----

@app.route('/')
def home():
    return redirect(url_for('login'))

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        student_name = request.form.get("student name")
        your_password = request.form.get("set your password")
        path = request.form.get("path")  # ✅ Capture SSC or INTER selection

        if student_name and your_password:
            if path == "ssc":
                return redirect(url_for('ssc', user=student_name))
            elif path == "inter":
                return redirect(url_for('inter', user=student_name))
            else:
                return render_template("index.html", error="Please select a valid path")
        else:
            return render_template("index.html", error="Please enter both student name and set your password")

    return render_template("index.html")

@app.route('/ssc', methods=['GET'])
def ssc():
    user = request.args.get("user", "Guest")
    return render_template("ssc.html", user=user)

@app.route('/inter', methods=['GET'])
def inter():
    user = request.args.get("user", "Guest")
    return render_template("inter.html", user=user)

# ---- SSC API ----
@app.route('/calculate_ssc', methods=['POST'])
def calculate_ssc():
    try:
        telugu = int(request.form.get("telugu", 0))
        hindi = int(request.form.get("hindi", 0))
        english = int(request.form.get("english", 0))
        maths = int(request.form.get("maths", 0))
        physicalScience = int(request.form.get("physicalScience", 0))
        biology = int(request.form.get("biology", 0))
        social = int(request.form.get("social", 0))

        # Validation
        if not (0 <= telugu <= 100 and 0 <= hindi <= 100 and
                0 <= english <= 100 and 0 <= maths <= 100 and
                0 <= physicalScience <= 50 and 0 <= biology <= 50 and
                0 <= social <= 100):
            return jsonify({"error": "Invalid marks entered"}), 400

        total = telugu + hindi + english + maths + physicalScience + biology + social
        max_total = 600
        percentage = (total / max_total) * 100

        return jsonify({
            "total": total,
            "maxTotal": max_total,
            "percentage": round(percentage, 2)
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 500

# ---- Intermediate API ----
@app.route('/calculate_inter', methods=['POST'])
def calculate_inter():
    try:
        # -------- 1st Year Marks --------
        sanskrit1 = int(request.form.get("sanskrit1", 0))
        english1 = int(request.form.get("english1", 0))
        maths1a = int(request.form.get("maths1a", 0))
        maths1b = int(request.form.get("maths1b", 0))
        physics1 = int(request.form.get("physics1", 0))
        chemistry1 = int(request.form.get("chemistry1", 0))

        # -------- 2nd Year Marks --------
        sanskrit2 = int(request.form.get("sanskrit2", 0))
        english2 = int(request.form.get("english2", 0))
        maths2a = int(request.form.get("maths2a", 0))
        maths2b = int(request.form.get("maths2b", 0))
        physics2 = int(request.form.get("physics2", 0))
        chemistry2 = int(request.form.get("chemistry2", 0))

        # ---- Validation ----
        if not (0 <= sanskrit1 <= 100 and 0 <= english1 <= 100 and
                0 <= maths1a <= 75 and 0 <= maths1b <= 75 and
                0 <= physics1 <= 60 and 0 <= chemistry1 <= 60 and
                0 <= sanskrit2 <= 100 and 0 <= english2 <= 100 and
                0 <= maths2a <= 75 and 0 <= maths2b <= 75 and
                0 <= physics2 <= 60 and 0 <= chemistry2 <= 60):
            return jsonify({"error": "Invalid marks entered"}), 400

        # ---- Totals ----
        y1_total = sanskrit1 + english1 + maths1a + maths1b + physics1 + chemistry1
        y2_total = sanskrit2 + english2 + maths2a + maths2b + physics2 + chemistry2

        y1_max = 470
        y2_max = 470

        y1_percent = (y1_total / y1_max) * 100
        y2_percent = (y2_total / y2_max) * 100

        final_total = y1_total + y2_total
        final_max = y1_max + y2_max
        final_percent = (final_total / final_max) * 100

        return jsonify({
            "firstYear": {
                "total": y1_total,
                "maxTotal": y1_max,
                "percentage": round(y1_percent, 2)
            },
            "secondYear": {
                "total": y2_total,
                "maxTotal": y2_max,
                "percentage": round(y2_percent, 2)
            },
            "final": {
                "total": final_total,
                "maxTotal": final_max,
                "percentage": round(final_percent, 2)
            }
        })

    except Exception as e:
        return jsonify({"error": str(e)}), 500

# ---- Main ----
if __name__ == '__main__':
    app.run(debug=True)
  