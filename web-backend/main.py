from flask import *
from admin import admin
from public import public
from shop import shop
from api import api


import os
app=Flask(__name__)
app.secret_key="abacd"

# Ensure required directories exist
with app.app_context():
    os.makedirs(os.path.join(app.root_path, 'static', 'uploads'), exist_ok=True)
    os.makedirs(os.path.join(app.root_path, 'static', 'qrcode'), exist_ok=True)
    os.makedirs(os.path.join(app.root_path, 'static', 'qr_code_product'), exist_ok=True)
app.register_blueprint(public)
app.register_blueprint(admin,url_prefix='/admin')
app.register_blueprint(shop,url_prefix='/shop')
app.register_blueprint(api,url_prefix='/api')
app.run(debug=True,port=5100,host="0.0.0.0")


