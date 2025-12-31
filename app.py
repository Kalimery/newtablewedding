import streamlit as st
import datetime
from database import get_connection

st.set_page_config(
    page_title="MariageBooking",
    layout="wide"
)

st.title("💍 MariageBooking – Gestion des Mariages")

menu = st.sidebar.selectbox(
    "Menu",
    [
        "Clients",
        "Salles",
        "Packs",
        "Réservations",
        "Paiements",
        "Invités"
    ]
)

conn = get_connection()
cur = conn.cursor()

# ================= CLIENT =================
if menu == "Clients":
    st.header("👤 Clients")

    nom = st.text_input("Nom")
    prenom = st.text_input("Prénom")
    cin = st.text_input("CIN")
    tel = st.text_input("Téléphone")
    email = st.text_input("Email")
    adresse = st.text_area("Adresse")

    if st.button("➕ Ajouter Client"):
        cur.execute("""
            INSERT INTO client
            (nom_client, prenom_client, CIN, telephone, email, adresse)
            VALUES (%s,%s,%s,%s,%s,%s)
        """, (nom, prenom, cin, tel, email, adresse))
        conn.commit()
        st.success("Client ajouté avec succès")

    cur.execute("SELECT * FROM client")
    st.dataframe(cur.fetchall())


# ================= SALLES =================
elif menu == "Salles":
    st.header("🏛️ Salles")

    nom = st.text_input("Nom de la salle")
    capacite = st.number_input("Capacité", min_value=0)
    prix = st.number_input("Prix de location", min_value=0.0)
    adresse = st.text_area("Adresse")

    if st.button("➕ Ajouter Salle"):
        cur.execute("""
            INSERT INTO salle
            (nom_salle, capacite, prix_location, adresse)
            VALUES (%s,%s,%s,%s)
        """, (nom, capacite, prix, adresse))
        conn.commit()
        st.success("Salle ajoutée")

    cur.execute("SELECT * FROM salle")
    st.dataframe(cur.fetchall())


# ================= PACKS =================
elif menu == "Packs":
    st.header("🎁 Packs Mariage")

    nom = st.text_input("Nom du pack")
    desc = st.text_area("Description")
    prix = st.number_input("Prix du pack", min_value=0.0)

    if st.button("➕ Ajouter Pack"):
        cur.execute("""
            INSERT INTO pack_marriage
            (nom_pack, description, prix_pack)
            VALUES (%s,%s,%s)
        """, (nom, desc, prix))
        conn.commit()
        st.success("Pack ajouté")

    cur.execute("SELECT * FROM pack_marriage")
    st.dataframe(cur.fetchall())


# ================= RÉSERVATIONS =================
elif menu == "Réservations":
    st.header("📅 Réservations")

    cur.execute("SELECT id_client, nom_client FROM client")
    clients = cur.fetchall()

    cur.execute("SELECT id_salle, nom_salle FROM salle")
    salles = cur.fetchall()

    cur.execute("SELECT id_pack, nom_pack FROM pack_marriage")
    packs = cur.fetchall()

    client = st.selectbox("Client", clients)
    salle = st.selectbox("Salle", salles)
    pack = st.selectbox("Pack", packs)

    date_event = st.date_input(
        "Date de l'événement",
        min_value=datetime.date.today()
    )

    invites = st.number_input("Nombre d'invités", min_value=0)

    if st.button("📌 Créer Réservation"):
        cur.execute("""
            INSERT INTO reservation
            (date_evenement, nombre_invites, id_client, id_salle, id_pack)
            VALUES (%s,%s,%s,%s,%s)
        """, (date_event, invites, client[0], salle[0], pack[0]))
        conn.commit()
        st.success("Réservation créée")

    cur.execute("SELECT * FROM reservation")
    st.dataframe(cur.fetchall())


# ================= PAIEMENTS =================
elif menu == "Paiements":
    st.header("💳 Paiements")

    cur.execute("SELECT id_reservation FROM reservation")
    reservations = cur.fetchall()

    reservation = st.selectbox("Réservation", reservations)
    montant = st.number_input("Montant", min_value=0.0)
    type_paiement = st.selectbox(
        "Type",
        ["Espèces", "Carte", "Virement"]
    )

    if st.button("💰 Enregistrer Paiement"):
        cur.execute("""
            INSERT INTO paiement
            (montant, type_paiement, id_reservation)
            VALUES (%s,%s,%s)
        """, (montant, type_paiement, reservation[0]))
        conn.commit()
        st.success("Paiement enregistré")

    cur.execute("SELECT * FROM paiement")
    st.dataframe(cur.fetchall())


# ================= INVITÉS =================
elif menu == "Invités":
    st.header("🎉 Invités")

    cur.execute("SELECT id_reservation FROM reservation")
    reservations = cur.fetchall()

    reservation = st.selectbox("Réservation", reservations)
    nom = st.text_input("Nom")
    prenom = st.text_input("Prénom")
    table = st.number_input("Numéro de table", min_value=1)

    if st.button("➕ Ajouter Invité"):
        cur.execute("""
            INSERT INTO invitation
            (nom_invite, prenom_invite, numero_de_table, id_reservation)
            VALUES (%s,%s,%s,%s)
        """, (nom, prenom, table, reservation[0]))
        conn.commit()
        st.success("Invité ajouté")

    cur.execute("SELECT * FROM invitation")
    st.dataframe(cur.fetchall())
