# 1 one
# from flask import Flask, render_template, request, session, redirect, url_for
# from database import create_tables, connect_db
# from face_auth import capture_face
# from face_matcher import verify_face
# from datetime import datetime
# import os

# app = Flask(__name__)
# app.secret_key = "face_voting_secret"

# # 🔥 CREATE TABLES
# create_tables()


# # ---------------- HOME ----------------
# @app.route('/')
# def home():
#     if 'admin' not in session:
#         return redirect(url_for('admin_login'))
#     return render_template("register.html")


# # ---------------- REGISTER FACE ----------------
# @app.route('/register', methods=['POST'])
# def register():

#     if 'admin' not in session:
#         return "Unauthorized ❌"

#     name = request.form['name']
#     voter_id = request.form['voter_id']

#     path = capture_face(voter_id)

#     conn = connect_db()
#     cursor = conn.cursor()

#     cursor.execute("""
#         UPDATE users 
#         SET name=?, face_path=? 
#         WHERE voter_id=?
#     """, (name, path, voter_id))

#     conn.commit()
#     conn.close()

#     return "Face Registered Successfully ✅"


# # ---------------- FACE LOGIN ----------------
# @app.route('/login', methods=['GET', 'POST'])
# def login():

#     base_dir = os.path.dirname(os.path.abspath(__file__))
#     faces_dir = os.path.join(base_dir, "static", "faces")

#     users = []
#     if os.path.exists(faces_dir):
#         users = [f.split('.')[0] for f in os.listdir(faces_dir)]

#     if request.method == 'POST':
#         match = verify_face()

#         if match:
#             session['voter_id'] = match
#             return redirect(url_for('vote_page'))
#         else:
#             return "Face Not Matched ❌"

#     return render_template("login.html", users=users)


# # ---------------- VOTE PAGE ----------------
# @app.route('/vote')
# def vote_page():

#     if 'voter_id' not in session:
#         return "Unauthorized ❌"

#     return render_template("vote.html", voter_id=session['voter_id'])


# # ---------------- STORE VOTE ----------------
# @app.route('/vote', methods=['POST'])
# def vote():

#     if 'voter_id' not in session:
#         return "Unauthorized ❌"

#     voter_id = session['voter_id']

#     # 🔥 FIX: normalize candidate value (IMPORTANT)
#     candidate_raw = request.form['candidate']
#     candidate = candidate_raw.replace("Candidate ", "")  # A, B, C, D

#     time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

#     conn = connect_db()
#     cursor = conn.cursor()

#     # ❌ prevent double voting
#     cursor.execute("SELECT * FROM votes WHERE voter_id=?", (voter_id,))
#     already = cursor.fetchone()

#     if already:
#         conn.close()
#         return "You already voted ❌"

#     # ✅ store vote
#     cursor.execute("""
#         INSERT INTO votes (voter_id, candidate, time)
#         VALUES (?, ?, ?)
#     """, (voter_id, candidate, time))

#     conn.commit()
#     conn.close()

#     return render_template("receipt.html",
#                            voter_id=voter_id,
#                            time=time)


# # ---------------- RESULTS ----------------
# @app.route('/results')
# def results():

#     if 'admin' not in session:
#         return redirect(url_for('admin_login'))

#     conn = connect_db()
#     cursor = conn.cursor()

#     all_candidates = ["A", "B", "C", "D"]

#     cursor.execute("""
#         SELECT candidate, COUNT(*) 
#         FROM votes 
#         GROUP BY candidate
#     """)

#     result = dict(cursor.fetchall())

#     labels = []
#     values = []

#     for c in all_candidates:
#         labels.append(c)
#         values.append(result.get(c, 0))

#     conn.close()

#     return render_template("results.html",
#                            labels=labels,
#                            values=values)


# # ---------------- ADMIN LOGIN ----------------
# @app.route('/admin', methods=['GET', 'POST'])
# def admin_login():

#     if request.method == 'POST':

#         username = request.form['username']
#         password = request.form['password']

#         if username == "admin" and password == "1234":
#             session['admin'] = True
#             return redirect(url_for('admin_dashboard'))
#         else:
#             return "Invalid Credentials ❌"

#     return render_template("admin_login.html")


# # ---------------- ADMIN DASHBOARD ----------------
# @app.route('/admin/dashboard')
# def admin_dashboard():

#     if 'admin' not in session:
#         return "Unauthorized ❌"

#     return render_template("admin_dashboard.html")


# # ---------------- LOGOUT ----------------
# @app.route('/logout')
# def logout():
#     session.clear()
#     return redirect(url_for('admin_login'))


# # ---------------- RUN ----------------
# if __name__ == "__main__":
#     app.run(debug=True)



# #2one runs correctly
# from flask import Flask, render_template, request, session, redirect, url_for
# from database import create_tables, connect_db
# from face_auth import capture_face
# from face_matcher import verify_face
# from datetime import datetime
# import os

# app = Flask(__name__)
# app.secret_key = "face_voting_secret"

# # CREATE DATABASE TABLES
# create_tables()


# # ---------------- HOME ----------------
# @app.route('/')
# def home():

#     if 'admin' not in session:
#         return redirect(url_for('admin_login'))

#     return render_template("register.html")


# # ---------------- REGISTER FACE ----------------
# @app.route('/register', methods=['POST'])
# def register():

#     if 'admin' not in session:
#         return "Unauthorized ❌"

#     name = request.form['name'].strip()
#     voter_id = request.form['voter_id'].strip().upper()

#     # Capture voter face
#     path = capture_face(voter_id)

#     if not path:
#         return "Face Capture Failed ❌"

#     conn = connect_db()
#     cursor = conn.cursor()

#     # Insert new voter or update existing voter
#     cursor.execute("""
#         INSERT INTO users (name, voter_id, face_path)
#         VALUES (?, ?, ?)
#         ON CONFLICT(voter_id)
#         DO UPDATE SET
#             name = excluded.name,
#             face_path = excluded.face_path
#     """, (name, voter_id, path))

#     conn.commit()
#     conn.close()

#     return "Face Registered Successfully ✅"


# # ---------------- FACE LOGIN ----------------
# @app.route('/login', methods=['GET', 'POST'])
# def login():

#     base_dir = os.path.dirname(os.path.abspath(__file__))
#     faces_dir = os.path.join(base_dir, "static", "faces")

#     users = []

#     if os.path.exists(faces_dir):

#         users = [
#             os.path.splitext(f)[0]
#             for f in os.listdir(faces_dir)
#             if f.lower().endswith(".jpg")
#         ]

#     if request.method == 'POST':

#         # Get selected Voter ID from webpage
#         selected_id = request.form['voter_id'].strip().upper()

#         # Verify selected Voter ID
#         match = verify_face(selected_id)

#         if match:

#             session['voter_id'] = match
#             session.modified = True

#             print("LOGIN SUCCESS:", session['voter_id'])

#             return redirect(url_for('vote_page'))

#         else:

#             return "Face Not Matched ❌"

#     return render_template("login.html", users=users)


# # ---------------- VOTE PAGE ----------------
# @app.route('/vote', methods=['GET'])
# def vote_page():

#     if 'voter_id' not in session:
#         return "Unauthorized ❌"

#     return render_template(
#         "vote.html",
#         voter_id=session['voter_id']
#     )


# # ---------------- STORE VOTE ----------------
# @app.route('/vote', methods=['POST'])
# def vote():

#     if 'voter_id' not in session:
#         return "Unauthorized ❌"

#     voter_id = session['voter_id']

#     candidate_raw = request.form['candidate']
#     candidate = candidate_raw.replace("Candidate ", "").strip()

#     # Validate candidate
#     if candidate not in ["A", "B", "C", "D"]:
#         return "Invalid Candidate ❌"

#     time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

#     conn = connect_db()
#     cursor = conn.cursor()

#     # Check duplicate voting
#     cursor.execute(
#         "SELECT * FROM votes WHERE voter_id=?",
#         (voter_id,)
#     )

#     already = cursor.fetchone()

#     if already:

#         conn.close()
#         return "You already voted ❌"

#     # Store vote
#     cursor.execute("""
#         INSERT INTO votes (voter_id, candidate, time)
#         VALUES (?, ?, ?)
#     """, (voter_id, candidate, time))

#     conn.commit()
#     conn.close()

#     return render_template(
#         "receipt.html",
#         voter_id=voter_id,
#         time=time
#     )


# # ---------------- RESULTS ----------------
# @app.route('/results')
# def results():

#     if 'admin' not in session:
#         return redirect(url_for('admin_login'))

#     conn = connect_db()
#     cursor = conn.cursor()

#     all_candidates = ["A", "B", "C", "D"]

#     cursor.execute("""
#         SELECT candidate, COUNT(*)
#         FROM votes
#         GROUP BY candidate
#     """)

#     result = dict(cursor.fetchall())

#     labels = []
#     values = []

#     for c in all_candidates:

#         labels.append(c)
#         values.append(result.get(c, 0))

#     conn.close()

#     return render_template(
#         "results.html",
#         labels=labels,
#         values=values
#     )


# # ---------------- ADMIN LOGIN ----------------
# @app.route('/admin', methods=['GET', 'POST'])
# def admin_login():

#     if request.method == 'POST':

#         username = request.form['username']
#         password = request.form['password']

#         if username == "admin" and password == "1234":

#             session['admin'] = True

#             return redirect(url_for('admin_dashboard'))

#         else:

#             return "Invalid Credentials ❌"

#     return render_template("admin_login.html")


# # ---------------- ADMIN DASHBOARD ----------------
# @app.route('/admin/dashboard')
# def admin_dashboard():

#     if 'admin' not in session:
#         return "Unauthorized ❌"

#     return render_template("admin_dashboard.html")


# # ---------------- LOGOUT ----------------
# @app.route('/logout')
# def logout():

#     session.clear()

#     return redirect(url_for('admin_login'))


# # ---------------- RUN ----------------
# if __name__ == "__main__":

#     app.run(debug=True)
    
    
 # 3rd trying implementing new
    
# from flask import Flask, render_template, request, session, redirect, url_for
# from database import create_tables, connect_db
# from face_auth import capture_face
# from face_matcher import verify_face, find_duplicate_face
# from datetime import datetime
# import os

# app = Flask(__name__)
# app.secret_key = "face_voting_secret"

# create_tables()


# # ---------------- HOME ----------------

# @app.route('/')
# def home():

#     if 'admin' not in session:
#         return redirect(url_for('admin_login'))

#     return render_template("register.html")


# # ---------------- REGISTER FACE ----------------

# @app.route('/register', methods=['POST'])
# def register():

#     if 'admin' not in session:
#         return "Unauthorized ❌"

#     name = request.form.get('name', '').strip()
#     voter_id = request.form.get('voter_id', '').strip().upper()

#     if not name or not voter_id:
#         return "Name and Voter ID are required ❌"

#     base_dir = os.path.dirname(os.path.abspath(__file__))

#     faces_dir = os.path.join(
#         base_dir,
#         "static",
#         "faces"
#     )

#     os.makedirs(faces_dir, exist_ok=True)

#     temporary_path = None

#     try:

#         conn = connect_db()
#         cursor = conn.cursor()

#         # Check whether this Voter ID already exists
#         cursor.execute(
#             "SELECT voter_id FROM users WHERE voter_id = ?",
#             (voter_id,)
#         )

#         existing_voter = cursor.fetchone()

#         # Capture face into temporary file
#         temporary_path = capture_face(voter_id)

#         if not temporary_path:
#             return "Face Capture Failed ❌"

#         # Check against all other registered faces
#         duplicate_id = find_duplicate_face(
#             temporary_path,
#             exclude_voter_id=voter_id
#         )

#         if duplicate_id:

#             print("Duplicate face belongs to:", duplicate_id)

#             return (
#                 "This face is already registered "
#                 "with another Voter ID: " + duplicate_id + " ❌"
#             )

#         # Validate that the new image contains exactly one detectable face
#         from face_matcher import extract_features

#         import cv2

#         captured_image = cv2.imread(temporary_path)

#         if captured_image is None or extract_features(captured_image) is None:
#             return "No single valid face detected. Please try again ❌"

#         # Save only after duplicate check succeeds
#         final_path = os.path.join(
#             faces_dir,
#             voter_id + ".jpg"
#         )

#         if not os.replace(temporary_path, final_path):
#             return "Unable to save face image ❌"

#         temporary_path = None

#         # Insert or update voter
#         cursor.execute("""
#             INSERT INTO users (name, voter_id, face_path)
#             VALUES (?, ?, ?)
#             ON CONFLICT(voter_id)
#             DO UPDATE SET
#                 name = excluded.name,
#                 face_path = excluded.face_path
#         """, (name, voter_id, final_path))

#         conn.commit()

#         return "Face Registered Successfully ✅"

#     except Exception as e:

#         print("REGISTRATION ERROR:", e)

#         return "Registration Failed ❌"

#     finally:

#         if temporary_path and os.path.exists(temporary_path):
#             os.remove(temporary_path)

#         try:
#             conn.close()
#         except:
#             pass


# # ---------------- FACE LOGIN ----------------

# @app.route('/login', methods=['GET', 'POST'])
# def login():

#     base_dir = os.path.dirname(os.path.abspath(__file__))

#     faces_dir = os.path.join(
#         base_dir,
#         "static",
#         "faces"
#     )

#     users = []

#     if os.path.exists(faces_dir):

#         users = [
#             os.path.splitext(f)[0]
#             for f in os.listdir(faces_dir)
#             if f.lower().endswith(".jpg")
#             and not f.lower().startswith("temp_")
#         ]

#     if request.method == 'POST':

#         selected_id = request.form['voter_id'].strip().upper()

#         match = verify_face(selected_id)

#         if match:

#             session['voter_id'] = match
#             session.modified = True

#             print("LOGIN SUCCESS:", session['voter_id'])

#             return redirect(url_for('vote_page'))

#         return "Face Not Matched ❌"

#     return render_template(
#         "login.html",
#         users=users
#     )


# # ---------------- VOTE PAGE ----------------

# @app.route('/vote', methods=['GET'])
# def vote_page():

#     if 'voter_id' not in session:
#         return "Unauthorized ❌"

#     return render_template(
#         "vote.html",
#         voter_id=session['voter_id']
#     )


# # ---------------- STORE VOTE ----------------

# @app.route('/vote', methods=['POST'])
# def vote():

#     if 'voter_id' not in session:
#         return "Unauthorized ❌"

#     voter_id = session['voter_id']

#     candidate_raw = request.form['candidate']

#     candidate = candidate_raw.replace(
#         "Candidate ",
#         ""
#     ).strip()

#     if candidate not in ["A", "B", "C", "D"]:
#         return "Invalid Candidate ❌"

#     time = datetime.now().strftime(
#         "%Y-%m-%d %H:%M:%S"
#     )

#     conn = connect_db()
#     cursor = conn.cursor()

#     cursor.execute(
#         "SELECT * FROM votes WHERE voter_id=?",
#         (voter_id,)
#     )

#     already = cursor.fetchone()

#     if already:

#         conn.close()

#         return "You already voted ❌"

#     cursor.execute("""
#         INSERT INTO votes (voter_id, candidate, time)
#         VALUES (?, ?, ?)
#     """, (voter_id, candidate, time))

#     conn.commit()
#     conn.close()

#     return render_template(
#         "receipt.html",
#         voter_id=voter_id,
#         time=time
#     )


# # ---------------- RESULTS ----------------

# @app.route('/results')
# def results():

#     if 'admin' not in session:
#         return redirect(url_for('admin_login'))

#     conn = connect_db()
#     cursor = conn.cursor()

#     all_candidates = ["A", "B", "C", "D"]

#     cursor.execute("""
#         SELECT candidate, COUNT(*)
#         FROM votes
#         GROUP BY candidate
#     """)

#     result = dict(cursor.fetchall())

#     labels = []
#     values = []

#     for c in all_candidates:

#         labels.append(c)
#         values.append(result.get(c, 0))

#     conn.close()

#     return render_template(
#         "results.html",
#         labels=labels,
#         values=values
#     )


# # ---------------- ADMIN LOGIN ----------------

# @app.route('/admin', methods=['GET', 'POST'])
# def admin_login():

#     if request.method == 'POST':

#         username = request.form['username']
#         password = request.form['password']

#         if username == "admin" and password == "1234":

#             session['admin'] = True

#             return redirect(url_for('admin_dashboard'))

#         return "Invalid Credentials ❌"

#     return render_template("admin_login.html")


# # ---------------- ADMIN DASHBOARD ----------------

# @app.route('/admin/dashboard')
# def admin_dashboard():

#     if 'admin' not in session:
#         return "Unauthorized ❌"

#     return render_template("admin_dashboard.html")


# # ---------------- LOGOUT ----------------

# @app.route('/logout')
# def logout():

#     session.clear()

#     return redirect(url_for('admin_login'))


# # ---------------- RUN ----------------

# if __name__ == "__main__":

#     app.run(debug=True)



##final updated previous code was rightly run

# from flask import Flask, render_template, request, session, redirect, url_for
# from database import create_tables, connect_db
# from face_auth import capture_face
# from face_matcher import verify_face, find_duplicate_face, extract_features
# from datetime import datetime
# import os
# import cv2

# app = Flask(__name__)
# app.secret_key = "face_voting_secret"

# BASE_DIR = os.path.dirname(os.path.abspath(__file__))
# FACES_DIR = os.path.join(BASE_DIR, "static", "faces")

# os.makedirs(FACES_DIR, exist_ok=True)

# create_tables()


# # ---------------- HOME ----------------

# @app.route('/')
# def home():

#     if 'admin' not in session:
#         return redirect(url_for('admin_login'))

#     return render_template("register.html")


# # ---------------- REGISTER FACE ----------------

# @app.route('/register', methods=['POST'])
# def register():

#     if 'admin' not in session:
#         return "Unauthorized ❌"

#     name = request.form.get('name', '').strip()
#     voter_id = request.form.get('voter_id', '').strip().upper()

#     if not name or not voter_id:
#         return "Name and Voter ID are required ❌"

#     temporary_path = None
#     conn = None

#     try:

#         conn = connect_db()
#         cursor = conn.cursor()

#         cursor.execute(
#             "SELECT voter_id FROM users WHERE voter_id = ?",
#             (voter_id,)
#         )

#         existing_voter = cursor.fetchone()

#         temporary_path = capture_face(voter_id)

#         if not temporary_path:
#             return "Face Capture Failed ❌"

#         captured_image = cv2.imread(temporary_path)

#         if captured_image is None or extract_features(captured_image) is None:
#             return "No single valid face detected. Please try again ❌"

#         duplicate_id = find_duplicate_face(
#             temporary_path,
#             exclude_voter_id=voter_id
#         )

#         if duplicate_id:
#             return (
#                 "This face is already registered "
#                 "with another Voter ID: " + duplicate_id + " ❌"
#             )

#         final_path = os.path.join(
#             FACES_DIR,
#             voter_id + ".jpg"
#         )

#         # Save the captured image after validation.
#         os.replace(temporary_path, final_path)
#         temporary_path = None

#         cursor.execute("""
#             INSERT INTO users (name, voter_id, face_path)
#             VALUES (?, ?, ?)
#             ON CONFLICT(voter_id)
#             DO UPDATE SET
#                 name = excluded.name,
#                 face_path = excluded.face_path
#         """, (name, voter_id, final_path))

#         conn.commit()

#         return "Face Registered Successfully ✅"

#     except Exception as e:

#         print("REGISTRATION ERROR:", e)
#         return "Registration Failed ❌"

#     finally:

#         if temporary_path and os.path.exists(temporary_path):
#             os.remove(temporary_path)

#         if conn:
#             conn.close()


# # ---------------- FACE LOGIN ----------------

# @app.route('/login', methods=['GET', 'POST'])
# def login():

#     users = []

#     if os.path.exists(FACES_DIR):

#         users = [
#             os.path.splitext(f)[0]
#             for f in os.listdir(FACES_DIR)
#             if f.lower().endswith(".jpg")
#             and not f.lower().startswith("temp_")
#         ]

#     if request.method == 'POST':

#         selected_id = request.form['voter_id'].strip().upper()

#         match = verify_face(selected_id)

#         if match:

#             session['voter_id'] = match
#             session.modified = True

#             print("LOGIN SUCCESS:", session['voter_id'])

#             return redirect(url_for('vote_page'))

#         return "Face Not Matched ❌"

#     return render_template("login.html", users=users)


# # ---------------- VOTE PAGE ----------------

# @app.route('/vote', methods=['GET'])
# def vote_page():

#     if 'voter_id' not in session:
#         return "Unauthorized ❌"

#     return render_template(
#         "vote.html",
#         voter_id=session['voter_id']
#     )


# # ---------------- STORE VOTE ----------------

# @app.route('/vote', methods=['POST'])
# def vote():

#     if 'voter_id' not in session:
#         return "Unauthorized ❌"

#     voter_id = session['voter_id']

#     candidate_raw = request.form['candidate']

#     candidate = candidate_raw.replace(
#         "Candidate ",
#         ""
#     ).strip()

#     if candidate not in ["A", "B", "C", "D"]:
#         return "Invalid Candidate ❌"

#     vote_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

#     conn = connect_db()
#     cursor = conn.cursor()

#     try:

#         cursor.execute(
#             "SELECT * FROM votes WHERE voter_id = ?",
#             (voter_id,)
#         )

#         already = cursor.fetchone()

#         if already:
#             return "You already voted ❌"

#         cursor.execute("""
#             INSERT INTO votes (voter_id, candidate, time)
#             VALUES (?, ?, ?)
#         """, (voter_id, candidate, vote_time))

#         cursor.execute("""
#             UPDATE users
#             SET voted = 1
#             WHERE voter_id = ?
#         """, (voter_id,))

#         conn.commit()

#         return render_template(
#             "receipt.html",
#             voter_id=voter_id,
#             time=vote_time
#         )

#     finally:
#         conn.close()


# # ---------------- RESULTS ----------------

# @app.route('/results')
# def results():

#     if 'admin' not in session:
#         return redirect(url_for('admin_login'))

#     conn = connect_db()
#     cursor = conn.cursor()

#     all_candidates = ["A", "B", "C", "D"]

#     cursor.execute("""
#         SELECT candidate, COUNT(*)
#         FROM votes
#         GROUP BY candidate
#     """)

#     result = dict(cursor.fetchall())

#     labels = all_candidates
#     values = [result.get(c, 0) for c in all_candidates]

#     conn.close()

#     return render_template(
#         "results.html",
#         labels=labels,
#         values=values
#     )


# # ---------------- MANAGE VOTERS ----------------

# @app.route('/manage-voters')
# def manage_voters():

#     if 'admin' not in session:
#         return redirect(url_for('admin_login'))

#     conn = connect_db()
#     cursor = conn.cursor()

#     cursor.execute("""
#         SELECT
#             users.voter_id,
#             users.name,
#             CASE
#                 WHEN EXISTS (
#                     SELECT 1
#                     FROM votes
#                     WHERE votes.voter_id = users.voter_id
#                 )
#                 THEN 'Voted'
#                 ELSE 'Pending'
#             END
#         FROM users
#         ORDER BY users.name
#     """)

#     voters = cursor.fetchall()

#     conn.close()

#     return render_template(
#         "manage_voters.html",
#         voters=voters
#     )


# # ---------------- DELETE VOTER ----------------

# @app.route('/delete-voter/<voter_id>', methods=['POST'])
# def delete_voter():

#     if 'admin' not in session:
#         return redirect(url_for('admin_login'))

#     voter_id = request.view_args['voter_id']

#     conn = connect_db()
#     cursor = conn.cursor()

#     try:

#         cursor.execute("""
#             SELECT face_path
#             FROM users
#             WHERE voter_id = ?
#         """, (voter_id,))

#         voter = cursor.fetchone()

#         if not voter:
#             return redirect(url_for('manage_voters'))

#         cursor.execute("""
#             SELECT 1
#             FROM votes
#             WHERE voter_id = ?
#         """, (voter_id,))

#         if cursor.fetchone():
#             return "This voter has already voted and cannot be deleted ❌"

#         cursor.execute(
#             "DELETE FROM users WHERE voter_id = ?",
#             (voter_id,)
#         )

#         conn.commit()

#         face_path = voter[0]

#         if face_path and os.path.exists(face_path):
#             os.remove(face_path)

#         return redirect(url_for('manage_voters'))

#     finally:
#         conn.close()


# # ---------------- ADMIN LOGIN ----------------

# @app.route('/admin', methods=['GET', 'POST'])
# def admin_login():

#     if request.method == 'POST':

#         username = request.form['username']
#         password = request.form['password']

#         if username == "admin" and password == "1234":

#             session['admin'] = True

#             return redirect(url_for('admin_dashboard'))

#         return "Invalid Credentials ❌"

#     return render_template("admin_login.html")


# # ---------------- ADMIN DASHBOARD ----------------

# @app.route('/admin/dashboard')
# def admin_dashboard():

#     if 'admin' not in session:
#         return redirect(url_for('admin_login'))

#     return render_template("admin_dashboard.html")


# # ---------------- LOGOUT ----------------

# @app.route('/logout')
# def logout():

#     session.clear()

#     return redirect(url_for('admin_login'))


# # ---------------- RUN ----------------

# if __name__ == "__main__":

#     app.run(debug=True)
    
    
    
##one last try

from flask import Flask, render_template, request, session, redirect, url_for
from database import create_tables, connect_db
from face_auth import capture_face
from face_matcher import verify_face, find_duplicate_face, extract_features
from datetime import datetime
import os
import cv2

app = Flask(__name__)
app.secret_key = os.environ.get("FLASK_SECRET_KEY")

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FACES_DIR = os.path.join(BASE_DIR, "static", "faces")

os.makedirs(FACES_DIR, exist_ok=True)

create_tables()


# ---------------- HOME ----------------

@app.route('/')
def home():

    if 'admin' not in session:
        return redirect(url_for('admin_login'))

    return render_template("register.html")


# ---------------- REGISTER FACE ----------------

@app.route('/register', methods=['POST'])
def register():

    if 'admin' not in session:
        return "Unauthorized ❌"

    name = request.form.get('name', '').strip()
    voter_id = request.form.get('voter_id', '').strip().upper()

    if not name or not voter_id:
        return "Name and Voter ID are required ❌"

    temporary_path = None
    conn = None

    try:

        conn = connect_db()
        cursor = conn.cursor()

        cursor.execute(
            "SELECT voter_id FROM users WHERE voter_id = ?",
            (voter_id,)
        )

        existing_voter = cursor.fetchone()

        temporary_path = capture_face(voter_id)

        if not temporary_path:
            return "Face Capture Failed ❌"

        captured_image = cv2.imread(temporary_path)

        if captured_image is None or extract_features(captured_image) is None:
            return "No single valid face detected. Please try again ❌"

        duplicate_id = find_duplicate_face(
            temporary_path,
            exclude_voter_id=voter_id
        )

        if duplicate_id:
            return (
                "This face is already registered "
                "with another Voter ID: " + duplicate_id + " ❌"
            )

        final_path = os.path.join(
            FACES_DIR,
            voter_id + ".jpg"
        )

        os.replace(temporary_path, final_path)
        temporary_path = None

        cursor.execute("""
            INSERT INTO users (name, voter_id, face_path)
            VALUES (?, ?, ?)
            ON CONFLICT(voter_id)
            DO UPDATE SET
                name = excluded.name,
                face_path = excluded.face_path
        """, (name, voter_id, final_path))

        conn.commit()

        return "Face Registered Successfully ✅"

    except Exception as e:

        print("REGISTRATION ERROR:", e)
        return "Registration Failed ❌"

    finally:

        if temporary_path and os.path.exists(temporary_path):
            os.remove(temporary_path)

        if conn:
            conn.close()


# ---------------- FACE LOGIN ----------------

@app.route('/login', methods=['GET', 'POST'])
def login():

    users = []

    if os.path.exists(FACES_DIR):

        users = [
            os.path.splitext(f)[0]
            for f in os.listdir(FACES_DIR)
            if f.lower().endswith(".jpg")
            and not f.lower().startswith("temp_")
        ]

    if request.method == 'POST':

        selected_id = request.form['voter_id'].strip().upper()

        match = verify_face(selected_id)

        if match:

            session['voter_id'] = match
            session.modified = True

            print("LOGIN SUCCESS:", session['voter_id'])

            return redirect(url_for('vote_page'))

        return "Face Not Matched ❌"

    return render_template("login.html", users=users)


# ---------------- VOTE PAGE ----------------

@app.route('/vote', methods=['GET'])
def vote_page():

    if 'voter_id' not in session:
        return "Unauthorized ❌"

    return render_template(
        "vote.html",
        voter_id=session['voter_id']
    )


# ---------------- STORE VOTE ----------------

@app.route('/vote', methods=['POST'])
def vote():

    if 'voter_id' not in session:
        return "Unauthorized ❌"

    voter_id = session['voter_id']

    candidate_raw = request.form['candidate']

    candidate = candidate_raw.replace(
        "Candidate ",
        ""
    ).strip()

    if candidate not in ["A", "B", "C", "D"]:
        return "Invalid Candidate ❌"

    vote_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    conn = connect_db()
    cursor = conn.cursor()

    try:

        cursor.execute(
            "SELECT * FROM votes WHERE voter_id = ?",
            (voter_id,)
        )

        already = cursor.fetchone()

        if already:
            return "You already voted ❌"

        cursor.execute("""
            INSERT INTO votes (voter_id, candidate, time)
            VALUES (?, ?, ?)
        """, (voter_id, candidate, vote_time))

        cursor.execute("""
            UPDATE users
            SET voted = 1
            WHERE voter_id = ?
        """, (voter_id,))

        conn.commit()

        return render_template(
            "receipt.html",
            voter_id=voter_id,
            time=vote_time
        )

    finally:
        conn.close()


# ---------------- RESULTS ----------------

@app.route('/results')
def results():

    if 'admin' not in session:
        return redirect(url_for('admin_login'))

    conn = connect_db()
    cursor = conn.cursor()

    try:

        all_candidates = ["A", "B", "C", "D"]

        cursor.execute("""
            SELECT candidate, COUNT(*)
            FROM votes
            GROUP BY candidate
        """)

        result = dict(cursor.fetchall())

        labels = all_candidates
        values = [result.get(c, 0) for c in all_candidates]

    finally:
        conn.close()

    return render_template(
        "results.html",
        labels=labels,
        values=values
    )


# ---------------- MANAGE VOTERS ----------------

@app.route('/manage-voters')
def manage_voters():

    if 'admin' not in session:
        return redirect(url_for('admin_login'))

    conn = connect_db()
    cursor = conn.cursor()

    try:

        cursor.execute("""
            SELECT
                users.voter_id,
                users.name,
                CASE
                    WHEN EXISTS (
                        SELECT 1
                        FROM votes
                        WHERE votes.voter_id = users.voter_id
                    )
                    THEN 'Voted'
                    ELSE 'Pending'
                END
            FROM users
            ORDER BY users.name
        """)

        voters = cursor.fetchall()

    finally:
        conn.close()

    return render_template(
        "manage_voters.html",
        voters=voters
    )


# ---------------- VOTER DETAILS ----------------

@app.route('/voter-details/<voter_id>')
def voter_details(voter_id):

    if 'admin' not in session:
        return redirect(url_for('admin_login'))

    conn = connect_db()
    cursor = conn.cursor()

    try:

        cursor.execute("""
            SELECT
                users.name,
                users.voter_id,
                CASE
                    WHEN EXISTS (
                        SELECT 1
                        FROM votes
                        WHERE votes.voter_id = users.voter_id
                    )
                    THEN 'Voted'
                    ELSE 'Pending'
                END,
                (
                    SELECT votes.time
                    FROM votes
                    WHERE votes.voter_id = users.voter_id
                    LIMIT 1
                )
            FROM users
            WHERE users.voter_id = ?
        """, (voter_id,))

        voter = cursor.fetchone()

    finally:
        conn.close()

    if not voter:
        return "Voter not found ❌", 404

    return render_template(
        "voter_details.html",
        voter=voter
    )


# ---------------- DELETE VOTER ----------------

@app.route('/delete-voter/<voter_id>', methods=['POST'])
def delete_voter(voter_id):

    if 'admin' not in session:
        return redirect(url_for('admin_login'))

    conn = connect_db()
    cursor = conn.cursor()

    try:

        cursor.execute("""
            SELECT face_path
            FROM users
            WHERE voter_id = ?
        """, (voter_id,))

        voter = cursor.fetchone()

        if not voter:
            return redirect(url_for('manage_voters'))

        cursor.execute("""
            SELECT 1
            FROM votes
            WHERE voter_id = ?
        """, (voter_id,))

        if cursor.fetchone():
            return "This voter has already voted and cannot be deleted ❌"

        cursor.execute(
            "DELETE FROM users WHERE voter_id = ?",
            (voter_id,)
        )

        conn.commit()

        face_path = voter[0]

        if face_path and os.path.exists(face_path):
            os.remove(face_path)

        return redirect(url_for('manage_voters'))

    finally:
        conn.close()


# ---------------- ADMIN LOGIN ----------------

@app.route('/admin', methods=['GET', 'POST'])
def admin_login():

    if request.method == 'POST':

        username = request.form['username']
        password = request.form['password']

        if (username == os.environ.get("ADMIN_USERNAME")
                and password == os.environ.get("ADMIN_PASSWORD")):

            session['admin'] = True
            return redirect(url_for('admin_dashboard'))

        return "Invalid Credentials ❌"

    return render_template("admin_login.html")


# ---------------- ADMIN DASHBOARD ----------------

@app.route('/admin/dashboard')
def admin_dashboard():

    if 'admin' not in session:
        return redirect(url_for('admin_login'))

    conn = connect_db()
    cursor = conn.cursor()

    try:

        # Total registered voters
        cursor.execute("SELECT COUNT(*) FROM users")
        total_voters = cursor.fetchone()[0]

        # Count unique registered voters who have voted
        cursor.execute("""
            SELECT COUNT(DISTINCT votes.voter_id)
            FROM votes
            INNER JOIN users
            ON votes.voter_id = users.voter_id
        """)

        total_votes = cursor.fetchone()[0]

        # Pending voters
        pending_voters = max(total_voters - total_votes, 0)

        # Voting percentage
        voting_percentage = (
            round((total_votes / total_voters) * 100, 2)
            if total_voters > 0
            else 0
        )

    finally:
        conn.close()

    return render_template(
        "admin_dashboard.html",
        total_voters=total_voters,
        total_votes=total_votes,
        pending_voters=pending_voters,
        voting_percentage=voting_percentage
    )


# ---------------- LOGOUT ----------------

@app.route('/logout')
def logout():

    session.clear()

    return redirect(url_for('admin_login'))


# ---------------- RUN ----------------

if __name__ == "__main__":

    app.run(debug=True)