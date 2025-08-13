from flask import Flask, render_template, flash, redirect, url_for
from forms import ProductReviewForm

app = Flask(__name__)
app.secret_key = "supersecretkey"

@app.route("/", methods=["GET", "POST"])
def review():
    form = ProductReviewForm()
    if form.validate_on_submit():
        flash("Thank you for your review!", "success")
        return redirect(url_for("review"))
    return render_template("review.html", form=form)

if __name__ == "__main__":
    app.run(debug=True)
