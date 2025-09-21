from flask import Flask, render_template, request, redirect, url_for
from database import Base, engine, SessionLocal
from models import Tache

app = Flask(__name__)

# Créer la base si elle n'existe pas
Base.metadata.create_all(bind=engine)

@app.route("/")
def index():
    session = SessionLocal()
    taches = session.query(Tache).all()
    session.close()
    return render_template("index.html", taches=taches)

@app.route("/ajouter", methods=["POST"])
def ajouter():
    titre = request.form.get("titre")
    description = request.form.get("description")
    if titre:
        session = SessionLocal()
        nouvelle_tache = Tache(titre=titre, description=description)
        session.add(nouvelle_tache)
        session.commit()
        session.close()
    return redirect(url_for("index"))

@app.route("/supprimer/<int:id>")
def supprimer(id):
    session = SessionLocal()
    tache = session.query(Tache).filter(Tache.id == id).first()
    if tache:
        session.delete(tache)
        session.commit()
    session.close()
    return redirect(url_for("index"))

@app.route("/terminer/<int:id>")
def terminer(id):
    session = SessionLocal()
    tache = session.query(Tache).filter(Tache.id == id).first()
    if tache:
        tache.terminee = True
        session.commit()
    session.close()
    return redirect(url_for("index"))

if __name__ == "__main__":
    app.run(debug=True)
