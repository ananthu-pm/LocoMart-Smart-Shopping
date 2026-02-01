from flask import *
from database import *
admin=Blueprint('admin',__name__)

@admin.route('/admin_home',methods=['get','post'])
def admin_home():
	return render_template('admin_home.html')

@admin.route('/admin_view_shops',methods=['get','post'])
def admin_view_shops():
	data={}
	q="SELECT * FROM `shops`"
	res=select(q)
	data['shops']=res

	if 'action' in request.args:
		action=request.args['action']
		sid=request.args['sid']

		q1="SELECT * FROM `shops` WHERE `shop_id`='%s'"%(sid)
		res=select(q1)
		log_id=res[0]['login_id']
	else:
		action=None

	if action=='accept':
		q="UPDATE `shops` SET `status`='accept' WHERE `shop_id`='%s'"%(sid)
		update(q)
		q1="UPDATE `login` SET `user_type`='shop' WHERE `login_id`='%s'"%(log_id)
		update(q1)

		# flash('accepted....')
		return redirect(url_for('admin.admin_view_shops',sid=sid))
	if action=='reject':
		q1="UPDATE `shops` SET `status`='reject' WHERE `shop_id`='%s'"%(sid)
		update(q1)
		# flash('rejected....')
		return redirect(url_for('admin.admin_view_shops',sid=sid))
	return render_template('admin_view_shops.html',data=data)


@admin.route('/admin_manage_product_category',methods=['get','post'])
def admin_manage_product_category():
	data={}
	q="SELECT * FROM `product_category` "
	res=select(q)
	data['category']=res

	if 'action' in request.args:
		action=request.args['action']
		cid=request.args['cid']
	else:
		action=None
	if action=='update':
		q="SELECT * FROM product_category WHERE category_id='%s'"%(cid)
		res=select(q)
		data['updatess']=res

	if action=='remove':
		q="delete FROM product_category WHERE category_id='%s'"%(cid)
		delete(q)
		# flash('removed..')
		return redirect(url_for('admin.admin_manage_product_category'))
	if 'submit' in request.form:

		cname=request.form['cname']
		q="INSERT INTO `product_category` (`category_name`) VALUES('%s')"%(cname)
		insert(q)
		# flash('category has been added...')
		return redirect(url_for('admin.admin_manage_product_category'))

	if 'submitss' in request.form:

		cname=request.form['cname']
		q="update `product_category` set `category_name`='%s' where category_id='%s'"%(cname,cid)
		update(q)
		# flash('successfully updated...')
		return redirect(url_for('admin.admin_manage_product_category'))
		
	return render_template('admin_manage_product_category.html',data=data)


@admin.route('/admin_manage_vendors',methods=['get','post'])
def admin_manage_vendors():
	data={}
	q="SELECT * FROM `vendors` "
	res=select(q)
	data['vendors']=res

	if 'action' in request.args:
		action=request.args['action']
		vid=request.args['vid']
	else:
		action=None
	if action=='update':
		q="SELECT * FROM vendors WHERE vendor_id='%s'"%(vid)
		res=select(q)
		data['updatess']=res

	if action=='remove':
		q="delete FROM vendors WHERE vendor_id='%s'"%(vid)
		delete(q)
		# flash('removed..')
		return redirect(url_for('admin.admin_manage_vendors'))
	if 'submit' in request.form:
		cmpny=request.form['cmpny']
		details=request.form['details']
		year=request.form['year']

		q="INSERT INTO `vendors`(`company_name`,`details`,`est_year`) VALUES('%s','%s','%s')"%(cmpny,details,year)
		insert(q)
		# flash('success')
		return redirect(url_for('admin.admin_manage_vendors'))
	if 'submitss' in request.form:
		cmpny=request.form['cmpny']
		details=request.form['details']
		year=request.form['year']

		q="update `vendors` set `company_name`='%s',`details`='%s',`est_year`='%s' where vendor_id='%s'"%(cmpny,details,year,vid)
		update(q)
		# flash('successfully updated...')
		return redirect(url_for('admin.admin_manage_vendors'))


	return render_template('admin_manage_vendors.html',data=data)

@admin.route('/admin_view_products',methods=['get','post'])
def admin_view_products():
	data={}
	q="SELECT * FROM `products` INNER JOIN `product_category` USING(`category_id`) INNER JOIN `vendors` USING(`vendor_id`) INNER JOIN `shops` USING(`shop_id`)"
	res=select(q)
	data['product']=res
	return render_template('admin_view_products.html',data=data)
@admin.route('/admin_view_stocks')
def admin_view_stocks():
	data={}
	q="SELECT * FROM `stocks` INNER JOIN `products` USING(`product_id`) INNER JOIN `vendors` USING(`vendor_id`)INNER JOIN `shops` USING(`shop_id`)"
	res=select(q)
	data['stock']=res
	return render_template('admin_view_stocks.html',data=data)

@admin.route('/admin_view_complaints_and_send_reply',methods=['get','post'])
def admin_view_complaints_and_send_reply():
	data={}
	q="SELECT *,CONCAT(`first_name`,' ',`last_name`) AS `name` FROM `complaints` INNER JOIN `users` USING(`user_id`)"
	res=select(q)
	data['complaints']=res

	j=0
	for i in range(1,len(res)+1):
		print('submit'+str(i))
		if 'submit'+str(i) in request.form:
			reply=request.form['reply'+str(i)]
			print(reply)
			print(j)
			print(res[j]['complaint_id'])
			q="update complaints set reply='%s' where complaint_id='%s'" %(reply,res[j]['complaint_id'])
			print(q)
			update(q)
			# flash("success")
			return redirect(url_for('admin.admin_view_complaints_and_send_reply')) 	
		j=j+1
		
	return render_template('admin_view_complaints_and_send_reply.html',data=data)

@admin.route('/admin_view_customers')
def admin_view_customers():
	data={}
	q="SELECT *,CONCAT(`first_name`,' ',`last_name`) AS`name`FROM `users`"
	res=select(q)
	data['customer']=res
	return render_template('admin_view_customers.html',data=data)

@admin.route('/admin_manage_delivery_boys',methods=['get','post'])
def admin_manage_delivery_boys():
	data={}
	q="SELECT *,CONCAT(`first_name`,' ',`last_name`)AS `name` FROM `delivery_boys`"
	res=select(q)
	data['delivery']=res

	if 'action' in request.args:
		action=request.args['action']
		bid=request.args['bid']
	else:
		action=None

	if action=='update':
		q="SELECT * FROM `delivery_boys` WHERE `boy_id`='%s'"%(bid)
		res=select(q)
		data['updatess']=res

	if action=='delete':
		q="DELETE FROM `delivery_boys` WHERE `boy_id`='%s'"%(bid)
		delete(q)
		# flash('deleted...')
		return redirect(url_for('admin.admin_manage_delivery_boys'))

	if 'submit' in request.form:
		fname=request.form['fname']
		lname=request.form['lname']
		hname=request.form['hname']
		place=request.form['place']
		pin=request.form['pin']
		phone=request.form['phone']
		email=request.form['email']
		uname=request.form['uname']
		pwd=request.form['pwd']
		q="INSERT INTO `login`(`username`,`password`,`user_type`)VALUES('%s','%s','deliveryboy')"%(uname,pwd)
		login_id=insert(q)

		q="INSERT INTO `delivery_boys`(`login_id`,`first_name`,`last_name`,`house_name`,`place`,`pincode`,`phone`,`email`,latitude,longitude)VALUES('%s','%s','%s','%s','%s','%s','%s','%s','0','0')"%(login_id,fname,lname,hname,place,pin,phone,email)
		insert(q)
		# flash('success...')
		return redirect(url_for('admin.admin_manage_delivery_boys'))

	if 'submits' in request.form:
		fname=request.form['fname']
		lname=request.form['lname']
		hname=request.form['hname']
		place=request.form['place']
		pin=request.form['pin']
		phone=request.form['phone']
		email=request.form['email']
		q="UPDATE `delivery_boys` SET `first_name`='%s',`last_name`='%s',`house_name`='%s',`place`='%s',`pincode`='%s',`phone`='%s',`email`='%s' WHERE `boy_id`='%s'"%(fname,lname,hname,place,pin,phone,email,bid)
		update(q)
		# flash('successfully updated...')
		return redirect(url_for('admin.admin_manage_delivery_boys'))


	return render_template('admin_manage_delivery_boys.html',data=data)




@admin.route('/admin_assign_courier',methods=['get','post'])
def admin_assign_courier():
	data={}
	q="select * from delivery_boys"
	res=select(q)
	data['cname']=res
	payment_id=request.args['payment_id']
	omid=request.args['omid']
	if 'submit' in request.form:
		cn=request.form['cname']
		q="INSERT INTO `delivery` VALUES(NULL,'%s','%s','assign',CURDATE())"%(omid,cn)
		insert(q)
		q="update `order_master` set `order_status`='dispatch' where order_master_id='%s'"%(omid)
		print(q)
		update(q)
		return redirect(url_for('admin.admin_home',payment_id=payment_id))
	return render_template('admin_assign_courier.html',data=data)


@admin.route('/admin_view_booking',methods=['get','post'])
def admin_view_booking():
	data={}
	q="SELECT * FROM `order_master`, `order_details` ,`users`,`products`, payment WHERE `users`.`user_id`=`order_master`.`user_id`  AND`order_master`.`order_master_id`=`order_details`.`order_master_id` AND `order_details`.`product_id`=`products`.`product_id` AND `order_master`.`order_master_id`=`payment`.`order_master_id`"
	print(q)
	res=select(q)
	data['view']=res

	return render_template('admin_view_booking.html',data=data)


@admin.route('/admin_viewd_delivery_status',methods=['get','post'])
def admin_viewd_delivery_status():
	data={}
	omid=request.args['omid']
	q="SELECT * FROM `order_master` WHERE `order_master_id`='%s'"%(omid)
	res=select(q)
	data['res']=res
	return render_template('admin_viewd_delivery_status.html',data=data)	


@admin.route('/admin_order_custom_details',methods=['get','post'])
def admin_order_custom_details():
	data={}
	cid=request.args['cid']
	q="SELECT * FROM `users` WHERE `user_id`='%s'"%(cid)
	res=select(q)
	data['view']=res

	return render_template('admin_order_custom_details.html',data=data)