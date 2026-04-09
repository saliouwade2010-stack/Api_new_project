from flask import Blueprint, request, jsonify
from database import get_connection

routes = Blueprint("routes", __name__)

# GET all people
@routes.route('/api/people', methods=['GET'])
def get_people():
    """
    Récupérer toutes les personnes
    ---
    parameters:
      - name: lname
        in: query
        type: string
        required: false
        description: Filtrer par nom
    responses:
      200:
        description: Liste des personnes
        schema:
          type: array
          items:
            properties:
              id:
                type: integer
              lname:
                type: string
              fname:
                type: string
              timestamp:
                type: string
    """
    lname = request.args.get("lname")
    conn = get_connection()
    cur = conn.cursor()
    if lname:
        cur.execute("SELECT * FROM person WHERE lname = ?", (lname,))
    else:
        cur.execute("SELECT * FROM person")
    rows = cur.fetchall()
    conn.close()
    return jsonify([dict(row) for row in rows])


# GET person by id
@routes.route('/api/people/<int:person_id>', methods=['GET'])
def get_person_by_id(person_id):
    """
    Récupérer une personne par ID
    ---
    parameters:
      - name: person_id
        in: path
        type: integer
        required: true
        description: ID de la personne
    responses:
      200:
        description: Personne trouvée
        schema:
          properties:
            id:
              type: integer
            lname:
              type: string
            fname:
              type: string
            timestamp:
              type: string
      404:
        description: Personne non trouvée
    """
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM person WHERE id = ?", (person_id,))
    row = cur.fetchone()
    conn.close()
    if row:
        return jsonify(dict(row))
    else:
        return jsonify({"error": "Personne non trouvée"}), 404


# POST add new person
@routes.route('/api/people', methods=['POST'])
def add_person():
    """
    Ajouter une personne
    ---
    parameters:
      - in: body
        name: body
        required: true
        schema:
          properties:
            lname:
              type: string
            fname:
              type: string
          required:
            - lname
            - fname
    responses:
      201:
        description: Personne ajoutée
        schema:
          properties:
            message:
              type: string
            id:
              type: integer
      400:
        description: Paramètres manquants
    """
    data = request.get_json()
    lname = data.get("lname")
    fname = data.get("fname")
    if not lname or not fname:
        return jsonify({"error": "lname et fname sont requis"}), 400
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO person (lname, fname, timestamp) VALUES (?, ?, datetime('now'))",
        (lname, fname)
    )
    conn.commit()
    person_id = cur.lastrowid
    conn.close()
    return jsonify({"message": "Personne ajoutée", "id": person_id}), 201


# PUT update person
@routes.route('/api/people/<int:person_id>', methods=['PUT'])
def update_person(person_id):
    """
    Modifier une personne
    ---
    parameters:
      - name: person_id
        in: path
        type: integer
        required: true
      - in: body
        name: body
        required: true
        schema:
          properties:
            lname:
              type: string
            fname:
              type: string
    responses:
      200:
        description: Personne mise à jour
      404:
        description: Personne non trouvée
    """
    data = request.get_json()
    lname = data.get("lname")
    fname = data.get("fname")
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM person WHERE id = ?", (person_id,))
    row = cur.fetchone()
    if not row:
        conn.close()
        return jsonify({"error": "Personne non trouvée"}), 404
    cur.execute(
        "UPDATE person SET lname = ?, fname = ? WHERE id = ?",
        (lname or row["lname"], fname or row["fname"], person_id)
    )
    conn.commit()
    conn.close()
    return jsonify({"message": "Personne mise à jour"}), 200


# DELETE person
@routes.route('/api/people/<int:person_id>', methods=['DELETE'])
def delete_person(person_id):
    """
    Supprimer une personne
    ---
    parameters:
      - name: person_id
        in: path
        type: integer
        required: true
    responses:
      200:
        description: Personne supprimée
      404:
        description: Personne non trouvée
    """
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM person WHERE id = ?", (person_id,))
    row = cur.fetchone()
    if not row:
        conn.close()
        return jsonify({"error": "Personne non trouvée"}), 404
    cur.execute("DELETE FROM person WHERE id = ?", (person_id,))
    conn.commit()
    conn.close()
    return jsonify({"message": "Personne supprimée"}), 200