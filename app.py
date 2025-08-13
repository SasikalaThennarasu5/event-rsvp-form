from flask import Flask, render_template, flash, redirect, url_for
from flask_wtf import FlaskForm
from wtforms import StringField, BooleanField, SubmitField
from wtforms.validators import DataRequired, Email

app = Flask(__name__)
app.secret_key = "secret123"  # Change in production


# Event RSVP Form
class RSVPForm(FlaskForm):
    name = StringField("Name", validators=[DataRequired()])
    email = StringField("Email", validators=[DataRequired(), Email()])
    will_attend = BooleanField("Will Attend?")
    submit = SubmitField("Submit RSVP")

@app.route("/")
def home():
    return redirect(url_for("rsvp"))

@app.route("/rsvp", methods=["GET", "POST"])
def rsvp():
    form = RSVPForm()
    if form.validate_on_submit():
        if form.will_attend.data:
            flash(f"Thanks {form.name.data}! We look forward to seeing you!", "success")
        else:
            flash(f"Sorry to miss you, {form.name.data}.", "warning")
        return redirect(url_for("rsvp"))
    return render_template("rsvp.html", form=form)


if __name__ == "__main__":
    app.run(debug=True)
