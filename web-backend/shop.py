from flask import *
from database import *
import uuid
import os
shop=Blueprint('shop',__name__)

@shop.route('/shop_home')
def shop_home():
	return render_template("shop_home.html")

@shop.route('/shop_view_product_category',methods=['get','post'])
def shop_view_product_category():
	data={}
	q="select * from `product_category`"
	res=select(q)
	data['product']=res

	return render_template('shop_view_product_category.html',data=data)

@shop.route('/shop_manage_product',methods=['get','post'])
def shop_manage_product():
	data={}
	cid=request.args['cid']

	q="SELECT * FROM `vendors`"
	res=select(q)
	data['vendors']=res

	q1="SELECT * FROM `products` INNER JOIN `product_category` USING(`category_id`) WHERE `shop_id`='%s' and category_id='%s'"%(session['shop_id'],cid)
	res1=select(q1)
	print(res1)
	data['add_prdt']=res1

	if 'action' in request.args:
		action=request.args['action']
		pid=request.args['pid']
	else:
		action=None
	if action=='update':
		q="SELECT * FROM products inner join vendors using(vendor_id) WHERE product_id='%s'"%(pid)
		res=select(q)
		data['updatess']=res

	if action=='remove':
		q="delete FROM products WHERE product_id='%s'"%(pid)
		delete(q)
		# flash('removed..')
		return redirect(url_for('shop.shop_manage_product',cid=cid,pid=pid))

	if 'submitss' in request.form:
		vid=request.form['vendor_id']
		product=request.form['product']
		details=request.form['details']
		price=request.form['price']
		image=request.files['image']
		filename = str(uuid.uuid4()) + image.filename
		db_path = "static/uploads/" + filename
		save_path = os.path.join(current_app.root_path, "static", "uploads", filename)
		image.save(save_path)

		q="UPDATE `products` SET `category_id`='%s',`vendor_id`='%s',`shop_id`='%s',`product_name`='%s',`details`='%s',`price`='%s',`image`='%s' WHERE `product_id`='%s'"%(cid,vid,session['shop_id'],product,details,price,db_path,pid)
		update(q)
		# flash('successfully updated...')
		return redirect(url_for('shop.shop_manage_product',cid=cid,pid=pid))

	if 'submit' in request.form:
		vid=request.form['vendor_id']
		product=request.form['product']
		details=request.form['details']
		price=request.form['price']
		image=request.files['image']
		filename = str(uuid.uuid4()) + image.filename
		db_path = "static/uploads/" + filename
		save_path = os.path.join(current_app.root_path, "static", "uploads", filename)
		image.save(save_path)

		q="INSERT INTO `products`(`category_id`,`vendor_id`,`shop_id`,`product_name`,`details`,`price`,`image`)VALUES('%s','%s','%s','%s','%s','%s','%s')"%(cid,vid,session['shop_id'],product,details,price,db_path)
		insert(q)
		# flash('success')

		return redirect(url_for('shop.shop_manage_product',cid=cid))
	return render_template('shop_manage_product.html',data=data)



@shop.route('/shop_view_added_product',methods=['get','post'])
def shop_view_added_product():
	data={}
	q1="SELECT * FROM `products` INNER JOIN `product_category` USING(`category_id`) WHERE `shop_id`='%s'"%(session['shop_id'])
	res1=select(q1)
	print(res1)
	data['add_prdt']=res1

	# if 'action' in request.args:
	# 	action=request.args['action']
	# 	pid=request.args['pid']
	# else:
	# 	action=None
	# if action=='update':
	# 	q="SELECT * FROM products inner join vendors using(vendor_id) WHERE product_id='%s'"%(pid)
	# 	res=select(q)
	# 	data['updatess']=res

	# if action=='remove':
	# 	q="delete FROM products WHERE product_id='%s'"%(pid)
	# 	delete(q)
	# 	# flash('removed..')
	# 	return redirect(url_for('shop.shop_view_added_product',cid=cid,pid=pid))

	# if 'submitss' in request.form:
	# 	vid=request.form['vendor_id']
	# 	product=request.form['product']
	# 	details=request.form['details']
	# 	price=request.form['price']
	# 	image=request.files['image']
	# 	path="static/uploads/"+str(uuid.uuid4())+image.filename
	# 	image.save(path)

	# 	q="UPDATE `products` SET `vendor_id`='%s',`shop_id`='%s',`product_name`='%s',`details`='%s',`price`='%s',`image`='%s' WHERE `product_id`='%s'"%(vid,session['shop_id'],product,details,price,path,pid)
	# 	update(q)
	# 	# flash('successfully updated...')
	# 	return redirect(url_for('shop.shop_view_added_product',pid=pid))
	return render_template('shop_view_added_product.html',data=data)




@shop.route('/shop_update_product_details',methods=['get','post'])
def shop_update_product_details():
	data={}
	pid=request.args['pid']
	q="SELECT * FROM products inner join vendors using(vendor_id) WHERE product_id='%s'"%(pid)
	print("qqqqqqqqqqqqqqqqqqqqqqqqqqqqqxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx",q)
	res=select(q)
	data['updatess']=res

	if 'submitss' in request.form:
		vid=request.form['vendor_id']
		product=request.form['product']
		details=request.form['details']
		price=request.form['price']
		image=request.files['image']
		filename = str(uuid.uuid4()) + image.filename
		db_path = "static/uploads/" + filename
		save_path = os.path.join(current_app.root_path, "static", "uploads", filename)
		image.save(save_path)

		q="UPDATE `products` SET `vendor_id`='%s',`shop_id`='%s',`product_name`='%s',`details`='%s',`price`='%s',`image`='%s' WHERE `product_id`='%s'"%(vid,session['shop_id'],product,details,price,db_path,pid)
		update(q)
		# flash('successfully updated...')
		return redirect(url_for('shop.shop_view_added_product',pid=pid))
	return render_template('shop_update_product_details.html',data=data)



@shop.route('/shop_view_and_update_stock',methods=['get','post'])
def shop_view_and_update_stock():
	data={}
	pid=request.args['pid']
	q1="SELECT * FROM `stocks` INNER JOIN `products` USING(`product_id`) WHERE `shop_id`='%s' and product_id='%s'"%(session['shop_id'],pid)
	print("qqqqqqqqqqqqqqqqqqqqqqqqqqqqq",q1)
	res1=select(q1)
	data['stock']=res1

	if 'action' in request.args:
		action=request.args['action']
		sid=request.args['sid']
	else:
		action=None
	if action=='update':
		q="SELECT * FROM stocks WHERE stock_id='%s'"%(sid)
		res=select(q)
		data['updatess']=res

	if action=='remove':
		q="delete FROM stocks WHERE stock_id='%s'"%(sid)
		delete(q)
		flash('removed..')
		return redirect(url_for('shop.shop_view_and_update_stock',sid=sid,pid=pid))


	if 'submits' in request.form:
		quantity=request.form['quantity']
		q="UPDATE `stocks` SET `quantity`=`quantity`+'%s',`date_time`=NOW() WHERE `stock_id`='%s'"%(quantity,sid)
		update(q)
		return redirect(url_for('shop.shop_view_and_update_stock',sid=sid,pid=pid))



	if 'submit' in request.form:
		quantity=request.form['quantity']
		Qr="SELECT * From stocks where product_id='%s'"%(pid)
		values=select(Qr)
		if values:
			flash="stock already added please update your stock below"
		else:
			q="INSERT INTO `stocks`(`product_id`,`quantity`,`date_time`) VALUES('%s','%s',curdate())"%(pid,quantity)
			insert(q)
			# flash('success')
			return redirect(url_for('shop.shop_view_and_update_stock',pid=pid))
	return render_template('shop_view_and_update_stock.html',data=data)

@shop.route('/shop_view_rating',methods=['get','post'])
def shop_view_rating():
	data={}
	pid=request.args['pid']
	q="SELECT *,CONCAT(`first_name`,' ',`last_name`) AS `user_name` FROM `ratings` INNER JOIN `users` USING(`user_id`) INNER JOIN `products` USING(`product_id`) where product_id='%s'"%(pid)
	res=select(q)
	data['rating']=res
	return render_template('shop_view_rating.html',data=data)

@shop.route('/shop_view_orders')
def shop_view_orders():
	data={}
	q="SELECT *,CONCAT(`first_name`,' ',`last_name`)AS `name` FROM `order_master` INNER JOIN `users` USING(`user_id`) INNER JOIN `shops` USING(`shop_id`)"
	print("myyyyyyyyyyyyyxxxxxxxxxxxxxxxx",q)
	res=select(q)
	data['order']=res

	if 'action' in request.args:
		action=request.args['action']
		mid=request.args['mid']
	else:
		action=None
	if action=='accept':
		q="UPDATE `order_master` SET `order_status`='accept' WHERE `order_master_id`='%s'"%(mid)
		res=update(q)
		flash('accepted...')
		return redirect(url_for('shop.shop_view_orders',mid=mid))
	return render_template('shop_view_orders.html',data=data)


@shop.route('/shop_view_order_details')
def shop_view_order_details():
	data={}
	mid=request.args['mid']
	q="SELECT * FROM `order_details` INNER JOIN `products` USING(`product_id`) where order_master_id='%s'"%(mid)
	res=select(q)
	data['order_details']=res

	return render_template('shop_view_order_details.html',data=data)


@shop.route('/shop_view_payment')
def shop_view_payment():
	data={}
	q="SELECT *,CONCAT(`first_name`,' ',`last_name`)AS `name` FROM `order_master` INNER JOIN `order_details` USING(`order_master_id`) INNER JOIN `users` USING(`user_id`) INNER JOIN `products` USING(`product_id`) WHERE `order_master`.`shop_id`='%s'"%(session['shop_id'])
	res=select(q)
	data['payment']=res

	if 'action' in request.args:
		action=request.args['action']
		mid=request.args['mid']
	else:
		action=None
	if action=='delivered':
		q="UPDATE `order_master` SET `order_status`='delivered' WHERE `order_master_id`='%s'"%(mid)
		update(q)
		flash('success...')
		return redirect(url_for('shop.shop_view_payment'))
	if action=='pickup':
		q="UPDATE `order_master` SET `order_status`='pickup' WHERE `order_master_id`='%s'"%(mid)
		update(q)
		flash('success...')
		return redirect(url_for('shop.shop_view_payment'))
	return render_template('shop_view_payment.html',data=data)

@shop.route('/shop_deliver',methods=['get','post'])
def shop_deliver():
	mid=request.args['mid']
	
	if 'submit' in request.form:
		status=request.form['status']
		q="UPDATE `order_master` SET `order_status`='%s' WHERE `order_master_id`='%s'"%(status,mid)
		res=update(q)
		flash('sucess...')
		return redirect(url_for('shop.shop_view_payment'))

	return render_template('shop_deliver.html')

shop.route('/shop_assign_delivery_boy',methods=['get','post'])
def shop_assign_delivery_boy():
	data={}
	q="SELECT *,CONCAT(`first_name`,' ',`last_name`) AS `name` FROM `delivery_boys`"
	res=select(q)
	data['boys']=res

	return render_template('shop_assign_delivery_boy.html',data=data)