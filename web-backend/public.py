from flask import *
from database import *
import uuid
import os

public=Blueprint('public',__name__)

@public.route("/",methods=['get','post'])
def index():
	if 'login' in request.form:
		username=request.form['username']
		password=request.form['password']
		q="select * from login where(username='%s' and password='%s')"%(username,password)
		res=select(q)
		if res:
			session['lid']=res[0]['login_id']
			if res[0]['user_type']=="admin":
				return redirect(url_for('admin.admin_home'))
			elif res[0]['user_type']=="shop":
				q="SELECT `shop_id` FROM `shops` WHERE `login_id`='%s'"%(session['lid'])
				res_shop=select(q)
				if res_shop:
					session['shop_id']=res_shop[0]['shop_id']
					return redirect(url_for('shop.shop_home'))
				else:
					flash('Shop profile not found. Please contact admin.')
			elif res[0]['user_type']=="pending":
				flash('Your account is pending approval by the admin.')
			else:
				flash('Access restricted to web dashboard.')
		else:
			flash('Wrong username/password')
	
	return render_template('main_home.html')

@public.route('/shop_register',methods=['get','post'])
def shop_register():
	
	if 'submit' in request.form:
		sname=request.form['sname']
		place=request.form['place']
		landmark=request.form['landmark']
		phone=request.form['phone']
		email=request.form['email']
		username=request.form['uname']
		password=request.form['pwd']
		image=request.files['image']
		# Generate a unique filename
		filename = str(uuid.uuid4()) + image.filename
		
		# Relative path for database
		db_path = "static/uploads/" + filename
		
		# Absolute path for saving
		save_path = os.path.join(current_app.root_path, "static", "uploads", filename)
		
		image.save(save_path)
		lati=request.form['lat']
		longi=request.form['lon']
		q1="INSERT INTO login(`username`,`password`,`user_type`) VALUES('%s','%s','pending')"%(username,password)
		login_id=insert(q1)
		q2="INSERT INTO `shops`(`login_id`,`shop_name`,`place`,`landmark`,`phone`,`email`,`status`,`shop_image`,`latitude`,`longitude`)VALUES('%s','%s','%s','%s','%s','%s','pending','%s','%s','%s')"%(login_id,sname,place,landmark,phone,email,db_path,lati,longi)
		res=insert(q2)
		# flash('success')
		return redirect(url_for("public.shop_register"))
	
	
		
	return render_template('shop_register.html')

