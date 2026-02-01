from flask import *
from database import *
import demjson3 as demjson
import qrcode
import uuid
import os

api=Blueprint("api",__name__)




@api.route('/login',methods=['get','post'])
def login():
	data={}
	username=request.args['username']
	password=request.args['password']
	latti=request.args['latti']
	longi=request.args['longi']
	
	q="select * from login where username='%s' and password='%s'" %(username,password)
	res=select(q)
	q="UPDATE `delivery_boys` SET `latitude`='%s' , `longitude`='%s' where login_id='%s'"%(latti,longi,res[0]['login_id'])
	update(q)
	if res:
	
		data['status']="success"
		data['method']="login"
		data['data']=res
		
	else:
		data['status']="failed"
		data['method']="login"
	return demjson.encode(data)


@api.route('/updatepasslocation')
def updatepasslocation():
	data={}
	latti=request.args['latti']
	longi=request.args['longi']
	lid=request.args['lo_gid']
	q="UPDATE `delivery_boys` SET `latitude`='%s' , `longitude`='%s' where login_id='%s'"%(latti,longi,lid)
	update(q)
	data['status']="success"
	data['method']="login"
	return str(data)


@api.route('/register',methods=['get','post'])
def register():
	data={}
	first_name=request.args['fname']
	last_name=request.args['lname']
	house_name=request.args['hname']
	place=request.args['place']
	pincode=request.args['pin']
	phone=request.args['phone']
	email=request.args['email']
	username=request.args['uname']
	password=request.args['pass']
	lati=request.args['lati']
	logi=request.args['logi']
	q="insert into login values(NULL,'%s','%s','user')"%(username,password)
	id=insert(q)
	q="insert into users values (NULL,'%s','%s','%s','%s','%s','%s','%s','%s','%s','%s')"%(id,first_name,last_name,house_name,place,pincode,phone,email,lati,logi)
	iid=insert(q)
	if iid:
		data['status']="success"
		data['method']="register"
		
	else:
		data['status']="failed"
		data['method']="register"
	return demjson.encode(data)









@api.route('/usersendcomplaint',methods=['get','post'])
def usersendcomplaint():
	data={}
	loginid=request.args['loginid']
	complaint=request.args['complaint']
	q="select * from users where login_id='%s'"%(loginid)
	res1=select(q)
	q="insert into complaints values(NULL,'%s','%s','pending',curdate())"%(res1[0]['user_id'],complaint)
	id=insert(q)
	if id:
		data['status']="success"
		data['method']="usersendcomplaint"
		data['data']=id
		
	else:
		data['status']="failed"
		data['method']="usersendcomplaint"
	return demjson.encode(data)



@api.route('/userviewcomplaints',methods=['get','post'])
def userviewcomplaints():
	data={}
	loginid=request.args['loginid']
	q="select * from users where login_id='%s'"%(loginid)
	res1=select(q)
	q="select * from complaints where user_id='%s'"%(res1[0]['user_id'])
	res=select(q)
	if res:
		data['status']="success"
		data['method']="userviewcomplaint"
		data['data']=res
		
	else:
		data['status']="failed"
		data['method']="userviewcomplaint"
	return demjson.encode(data)

	





@api.route('/add_to_cart',methods=['get','post'])
def add_to_cart():
	data={}

	shop_id=request.args['shop_id']
	login_id=request.args['loginid']
	product_id=request.args['product_id']
	qty=request.args['qty']
	total=request.args['total']
	q="select * from users where login_id='%s'"%(login_id)
	res=select(q)
	q="select * from order_master where user_id='%s' and shop_id='%s' and order_status='pending'"%(res[0]['user_id'],shop_id)
	res1=select(q)
	if res1:
		q="insert into order_details values(NULL,'%s','%s','%s','%s')"%(res1[0]['order_master_id'],product_id,qty,total)
		insert(q)
		q="update order_master set total=total+'%s' where order_master_id='%s'"%(total,res1[0]['order_master_id'])
		update(q)
	else:
		q="insert into order_master values(NULL,'%s','%s',now(),'%s','pending')"%(res[0]['user_id'],shop_id,total)
		id=insert(q)
		q="insert into order_details values(NULL,'%s','%s','%s','%s')"%(id,product_id,qty,total)
		insert(q)
	



	
	
	data['status']="success"
	data['method']="add_to_cart"
	data['data']=res
	

	return demjson.encode(data)


@api.route('/cart',methods=['get','post'])
def cart():
	data={}

	login_id=request.args['login_id']

	q="select * from users where login_id='%s'"%(login_id)
	res=select(q)
	q="select * from order_master inner join shops using(shop_id) where user_id='%s' and order_status='pending'"%(res[0]['user_id'])
	res1=select(q)
	



	if res1:
	
		data['status']="success"
		data['method']="cart"
		data['data']=res1
		
	else:
		data['status']="failed"
		data['method']="cart"
	return demjson.encode(data)







@api.route('/payments',methods=['get','post'])
def payments():
	data={}

	platform=request.args['platform']
	order_master_id=request.args['booking_master_id']

	if platform=="Pick UP":
		filename = str(uuid.uuid4()) + ".png"
		db_path = "static/qrcode/" + filename
		save_path = os.path.join(current_app.root_path, "static", "qrcode", filename)
		img = qrcode.make(order_master_id)
		img.save(save_path)

	q="update order_master set order_status='%s' where order_master_id='%s'"%(platform,order_master_id)
	update(q)
	q="select * from order_details where order_master_id='%s'"%(order_master_id)
	res=select(q)
	data['details']=res
	for i in res:
		q="update stocks set quantity=quantity-'%s' where product_id='%s'"%(i['quantity'],i['product_id'])
		id=update(q)

	if id:
	
		data['status']="success"
		data['method']="payments"
		data['data']=id
		
	else:
		data['status']="success"
		data['method']="payments"
	return demjson.encode(data)



@api.route('/myorders',methods=['get','post'])
def myorders():
	data={}

	login_id=request.args['login_id']

	q="select * from users where login_id='%s'"%(login_id)
	res=select(q)
	q="select * from order_master inner join shops using(shop_id) where user_id='%s' and order_status!='pending'"%(res[0]['user_id'])
	res1=select(q)
	
	if res1:
	
		data['status']="success"
		data['method']="myorders"
		data['data']=res1
		
	else:
		data['status']="failed"
		data['method']="myorders"
	return demjson.encode(data)


@api.route('/view_qr_code/',methods=['get','post'])
def view_qr_code():
	data={}

	omid=request.args['omid']

	q="update order_master set order_status='Delivered' where order_master_id='%s'"%(omid)
	update(q)
	
	data['status']="success"
	data['method']="view_qr_code"
		
	return demjson.encode(data)



@api.route('/order_details',methods=['get','post'])
def order_details():
	data={}
	order_master_id=request.args['order_master_id']
	
	
	q="select * from order_details inner join products using(product_id) inner join product_category using(category_id) inner join vendors using(vendor_id)  where order_master_id='%s'"%(order_master_id)
	res=select(q)


	if res:
	
		data['status']="success"
		data['method']="order_details"
		data['data']=res
		
	else:
		data['status']="failed"
		data['method']="order_details"
	return demjson.encode(data)



@api.route('/suggestions',methods=['get','post'])
def suggestions():
	data={}

	login_id=request.args['login_id']
	
	q="select * from users where login_id='%s'"%(login_id)
	res=select(q)
	q="select * from suggestions inner join products using(product_id) inner join product_category using(category_id) inner join vendors using(vendor_id) where user_id='%s'"%(res[0]['user_id'])
	res1=select(q)
	



	if res1:
	
		data['status']="success"
		data['method']="suggestions"
		data['data']=res1
		
	else:
		data['status']="failed"
		data['method']="suggestions"
	return demjson.encode(data)



@api.route('/order_history',methods=['get','post'])
def order_history():
	data={}

	login_id=request.args['login_id']
	
	q="select * from users where login_id='%s'"%(login_id)
	res=select(q)
	q="select * from order_master inner join order_details using(order_master_id) inner join products using(product_id) inner join vendors using(vendor_id) inner join product_category using(category_id) where order_master.user_id='%s' and order_status='paid'"%(res[0]['user_id'])
	res1=select(q)
	if res1:
	
		data['status']="success"
		data['method']="order_history"
		data['data']=res1
		
	else:
		data['status']="failed"
		data['method']="order_history"
	return demjson.encode(data)








@api.route('/Review',methods=['get','post'])
def Review():
	data={}
	login_id=request.args['login_id']
	product_id=request.args['product_id']
	rate=request.args['rating']
	review=request.args['review']

	q="select * from users where login_id='%s'"%(login_id)
	res=select(q)
	q="select * from ratings where user_id='%s' and product_id='%s'"%(res[0]['user_id'],product_id)
	res1=select(q)
	if res1:
		q="update ratings set rate='%s',review='%s' where rating_id='%s'"%(rate,review,res1[0]['rating_id'])
		id=update(q)
	else:

		q="insert into ratings values(NULL,'%s','%s','%s','%s',now())"%(res[0]['user_id'],product_id,rate,review)
		id=insert(q)
	if id:
		data['status']="success"
		data['method']="Review"
		data['data']=id
		
	else:
		data['status']="failed"
		data['method']="Review"
	return demjson.encode(data)



@api.route('/ViewReview',methods=['get','post'])
def ViewReview():
	data={}
	login_id=request.args['login_id']
	product_id=request.args['product_id']
	q="select * from users where login_id='%s'"%(login_id)
	res=select(q)
	q="select * from ratings inner join products using(product_id) where product_id='%s' and user_id='%s' "%(product_id,res[0]['user_id'])
	res=select(q)
	if res:
		data['status']="success"
		data['method']="ViewReview"
		data['data']=res[0]['rate']
		data['data1']=res[0]['review']
		
	else:
		data['status']="failed"
		data['method']="ViewReview"
	return demjson.encode(data)



@api.route('/DeliveryOrders',methods=['get','post'])
def DeliveryOrders():
	data={}
	login_id=request.args['login_id']
	
	q="select * from delivery_boys where login_id='%s'"%(login_id)
	res=select(q)
	q="select *,shops.place as splace,users.place as uplace,delivery.date_time as ddate,users.phone as uphone,shops.phone as sphone from delivery inner join order_master using(order_master_id) inner join users using(user_id) inner join shops using(shop_id) where boy_id='%s' and delivery.status='pending' "%(res[0]['boy_id'])
	res1=select(q)
	if res1:
		data['status']="success"
		data['method']="DeliveryOrders"
		data['data']=res1
		
		
	else:
		data['status']="failed"
		data['method']="DeliveryOrders"
	return demjson.encode(data)


	




@api.route('/pickuped',methods=['get','post'])
def pickuped():
	data={}
	delivery_id=request.args['delivery_id']
	q="update delivery set status='pickuped' where delivery_id='%s'"%(delivery_id)
	id=update(q)
	q="select * from delivery inner join order_master using(order_master_id) where delivery_id='%s'"%(delivery_id)
	res=select(q)
	q="update order_master set order_status='pickuped' where order_master_id='%s'"%(res[0]['order_master_id'])
	res1=update(q)
	

	if res1:
		data['status']="success"
		data['method']="pickuped"
		data['data']=res1
		
		
	else:
		data['status']="failed"
		data['method']="pickuped"
	return demjson.encode(data)



	



@api.route('/details',methods=['get','post'])
def details():
	data={}
	delivery_id=request.args['delivery_id']
	q="select * from delivery inner join order_master using(order_master_id) where delivery_id='%s'"%(delivery_id)
	res=select(q)
	
	
	q="select * from order_details inner join products using(product_id) inner join product_category using(category_id) inner join vendors using(vendor_id)  where order_master_id='%s'"%(res[0]['order_master_id'])
	res=select(q)


	if res:
	
		data['status']="success"
		data['method']="details"
		data['data']=res
		
	else:
		data['status']="failed"
		data['method']="details"
	return demjson.encode(data)







@api.route('/PickedOrders',methods=['get','post'])
def PickedOrders():
	data={}
	login_id=request.args['login_id']
	
	q="select * from delivery_boys where login_id='%s'"%(login_id)
	res=select(q)
	q="select *,shops.place as splace,users.place as uplace,delivery.date_time as ddate,users.phone as uphone,shops.phone as sphone from delivery inner join order_master using(order_master_id) inner join users using(user_id) inner join shops using(shop_id) where boy_id='%s' and delivery.status='pickuped' "%(res[0]['boy_id'])
	res1=select(q)
	if res1:
		data['status']="success"
		data['method']="PickedOrders"
		data['data']=res1
		
		
	else:
		data['status']="failed"
		data['method']="PickedOrders"
	return demjson.encode(data)







@api.route('/delivered',methods=['get','post'])
def delivered():
	data={}
	delivery_id=request.args['delivery_id']
	q="update delivery set status='delivered' where delivery_id='%s'"%(delivery_id)
	id=update(q)
	q="select * from delivery inner join order_master using(order_master_id) where delivery_id='%s'"%(delivery_id)
	res=select(q)
	q="update order_master set order_status='delivered' where order_master_id='%s'"%(res[0]['order_master_id'])
	res1=update(q)
	

	if res1:
		data['status']="success"
		data['method']="delivered"
		data['data']=res1
		
		
	else:
		data['status']="failed"
		data['method']="delivered"
	return demjson.encode(data)
# ///////////////////////////////////////////



@api.route('/delivery_boy_near_order',methods=['get','post'])
def delivery_boy_near_order():
	data={}
	logind=request.args['logind']
	omid=request.args['omid']
	lati=request.args['lati']
	logi=request.args['logi']
	# q="SELECT * FROM `delivery`  INNER JOIN `order_master` USING(`order_master_id`) INNER JOIN `order_details` USING(`order_master_id`) inner join shops using(shop_id) INNER JOIN `users` USING(`user_id`) WHERE order_status='Ordered' group by order_master_id "
	q="SELECT * FROM `order_master` INNER JOIN `order_details` USING(`order_master_id`) INNER JOIN shops USING(shop_id) INNER JOIN `users` USING(`user_id`) WHERE order_status='Ordered' GROUP BY order_master_id "
	print(q,"uuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuu")
	# q="SELECT *,,(3959 * ACOS ( COS ( RADIANS('%s') ) * COS( RADIANS( latitude) ) * COS( RADIANS( longitude ) - RADIANS('%s') ) + SIN ( RADIANS('%s') ) * SIN( RADIANS(latitude ) ))) AS user_distance  FROM `delivery`  INNER JOIN `order_master` USING(`order_master_id`) INNER JOIN `order_details` USING(`order_master_id`) inner join shops using(shop_id) INNER JOIN `users` USING(`user_id`) WHERE  order_status='Ordered'  group by order_master_id HAVING user_distance<31.068 " % (lati,logi,lati)
	print(q)
	res=select(q)

	if res :
		data['status']  = 'success'
		data['data'] = res
	else:
		data['status']	= 'failed'
	data['method']='delivery_boy_near_order'
	return  demjson.encode(data)

@api.route('/delivery_boy_pickup',methods=['get','post'])
def delivery_boy_pickup():
	data={}
	odmid=request.args['odm_id']
	lid=request.args['login_id']

	q="INSERT INTO `settodeliver` VALUES(null,(SELECT `boy_id` FROM `delivery_boys` WHERE `login_id`='%s'),'%s','Pickedup')" %(lid,odmid)
	insert(q)
	q="update order_master set order_status='Pickedup' where order_master_id='%s'" %(odmid)
	update(q)
	q="INSERT INTO `delivery` VALUES(NULL,'%s',(SELECT `boy_id` FROM `delivery_boys` WHERE `login_id`='%s'),'PickUp',CURDATE())" %(odmid,lid)
	insert(q)
	data['status']  = 'success'
	
	data['method']='delivery_boy_pickup'
	return  demjson.encode(data)

# @api.route('/delivery_boy_Deliverd',methods=['get','post'])
# def delivery_boy_Deliverd():
# 	data={}
# 	odmid=request.args['odm_id']
# 	lid=request.args['login_id']

# 	q="update settodeliver set status='Delivered' where order_master_id='%s'" %(odmid)
# 	update(q)
# 	q="update order_master set order_status='Deliverd' where order_master_id='%s'" %(odmid)
# 	update(q)
# 	q="update delivery set status='Deliverd' where order_master_id='%s'" %(odmid)
# 	update(q)
# 	data['status']  = 'success'
	
# 	data['method']='delivery_boy_Deliverd'
# 	return  demjson.encode(data)




@api.route('/delivery_boy_pickedup_order',methods=['get','post'])
def delivery_boy_pickedup_order():
	data={}
	
	# lati=request.args['lati']
	login_id=request.args['login_id']
	q="select *,concat(users.first_name,' ',users.last_name) as userss from settodeliver inner join order_master using(order_master_id) inner join users using(user_id) where order_master.order_status='Pickedup' and settodeliver.deliveryboy_id=(SELECT `boy_id` FROM `delivery_boys` WHERE `login_id`='%s')" %(login_id)
	print("iiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiii",q)
	res=select(q)
	print(res)

	if res :
		data['status']  = 'success'
		data['data'] = res
	else:
		data['status']	= 'failed'
	data['method']='delivery_boy_pickedup_order'
	return  demjson.encode(data)

@api.route('/delivery_boy_delivered',methods=['get','post'])
def delivery_boy_delivered():
	data={}
	
	odmid=request.args['odm_id']
	lid=request.args['login_id']

	q="update settodeliver set status='Delivered' where order_master_id='%s'" %(odmid)
	update(q)
	q="update order_master set order_status='Delivered' where order_master_id='%s'" %(odmid)
	update(q)

	data['status']  = 'success'
	
	data['method']='delivery_boy_delivered'
	return  demjson.encode(data)











############################################usernew


@api.route('/viewshops',methods=['get','post'])
def viewshops():
	data={}
	
	
	# q="select * from shops where status='accept' "
	# q="SELECT *,(3959 * ACOS ( COS ( RADIANS('9.9763545') ) * COS( RADIANS( latitude) ) * COS( RADIANS( longitude ) - RADIANS('76.2862946') ) + SIN ( RADIANS('9.9763545') ) * SIN( RADIANS(latitude ) ))) AS user_distance  FROM shops INNER JOIN  `products` USING(shop_id) INNER JOIN `stocks` USING(`product_id`) where status='accept' group by shop_id HAVING user_distance<31.068"
	q="SELECT *,(3959 * ACOS ( COS ( RADIANS('9.9763545') ) * COS( RADIANS( latitude) ) * COS( RADIANS( longitude ) - RADIANS('76.2862946') ) + SIN ( RADIANS('9.9763545') ) * SIN( RADIANS(latitude ) ))) AS user_distance  FROM `login` INNER JOIN  shops USING(`login_id`) WHERE `user_type`='shop' GROUP BY shop_id HAVING user_distance<31.068"
	print("view shop1111111111111111111111111111",q)
	res=select(q)
	data['status']="success"
	data['method']="viewshops"
	data['data']=res
	# if res:
	
	# 	data['status']="success"
	# 	data['method']="viewshops"
	# 	data['data']=res
	# else:
	# 	data['status']="failed"
	# 	data['method']="viewshops"
	return demjson.encode(data)



@api.route('/viewcategory',methods=['get','post'])
def viewcategory():
	data={}
	
	q="select * from product_category"
	res=select(q)
	if res:
		data['status']="success"
		data['method']="viewcategory"
		data['data']=res
		
	else:
		data['status']="failed"
		data['method']="viewcategory"
	return demjson.encode(data)




@api.route('/viewproductsbycategory',methods=['get','post'])
def viewproductsbycategory():
	data={}
	cat_id=request.args['catid']
	shop_id=request.args['shop_id']
	if shop_id =="0":
		q="select * from stocks inner join  products using(product_id) inner join shops using (shop_id) inner join product_category using(category_id) where   category_id='%s' "%(cat_id)
		print ("view by category_______________________________________________________________",q)
		res=select(q)
		print ("view by category_______________________________________________________________",res)
		l=[]
		if res:
			for i in res:
				val=i['product_id']
				qr="SELECT  AVG(`rate`) AS rate FROM `ratings` WHERE `product_id`='%s'"%(val)
				result=select(qr)
				if result[0]['rate'] is not None:
					print("my resultxxxxxxxxxxxxxxx",result)
					l.append({"shop_id":i["shop_id"],"product_id":i["product_id"],"product_name":i['product_name'],"quantity":i['quantity'],"image":i['image'],"price":i['price'],"details":i['details'],"rate":result[0]['rate']})
				else:
					l.append({"shop_id":i["shop_id"],"product_id":i["product_id"],"product_name":i['product_name'],"quantity":i['quantity'],"image":i['image'],"price":i['price'],"details":i['details'],"rate":"0"})
	else:
		q="select * from stocks inner join  products using(product_id) inner join shops using (shop_id) inner join product_category using(category_id) where shop_id='%s' and  category_id='%s' "%(shop_id,cat_id)
	print ("view by category_______________________________________________________________",q)
	res=select(q)
	print ("view by category_______________________________________________________________",res)
	l=[]
	if res:
		for i in res:
			val=i['product_id']
			qr="SELECT  AVG(`rate`) AS rate FROM `ratings` WHERE `product_id`='%s'"%(val)
			result=select(qr)
			if result[0]['rate'] is not None:
				print("my resultxxxxxxxxxxxxxxx",result)
				l.append({"shop_id":i["shop_id"],"product_id":i["product_id"],"product_name":i['product_name'],"quantity":i['quantity'],"image":i['image'],"price":i['price'],"details":i['details'],"rate":result[0]['rate']})
			else:
				l.append({"shop_id":i["shop_id"],"product_id":i["product_id"],"product_name":i['product_name'],"quantity":i['quantity'],"image":i['image'],"price":i['price'],"details":i['details'],"rate":"0"})

	if l:
		
		data['status']="success"
		data['method']="User_view_cat_products"
		data['data']=l
		
	else:
		data['status']="failed"
		data['method']="User_view_cat_products"
	return demjson.encode(data)




@api.route('/viewproductsbyrating',methods=['get','post'])
def viewproductsbyrating():
	data={}

	shop_id=request.args['shop_id']
	
	if shop_id =="0":
		
		q="SELECT * FROM  stocks inner join  products using(product_id) INNER JOIN  ratings  USING(product_id) inner join shops using(shop_id) inner join product_category using(category_id)  ORDER BY rate DESC "
		print("search by ratinggggggggggggggggggggg__________________________",q)
		res=select(q)
		# print("heelooooooooam here lattiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiii",res)


		l=[]
		if res:
			for i in res:
				val=i['product_id']
				qr="SELECT  AVG(`rate`) AS rate FROM `ratings` WHERE `product_id`='%s'"%(val)
				result=select(qr)
				if result[0]['rate'] is not None:
					print("my resultxxxxxxxxxxxxxxx",result)
					l.append({"shop_id":i["shop_id"],"product_id":i["product_id"],"product_name":i['product_name'],"quantity":i['quantity'],"image":i['image'],"price":i['price'],"details":i['details'],"rate":result[0]['rate']})
				else:
					l.append({"shop_id":i["shop_id"],"product_id":i["product_id"],"product_name":i['product_name'],"quantity":i['quantity'],"image":i['image'],"price":i['price'],"details":i['details'],"rate":"0"})
	else:
			
		q="SELECT * FROM  stocks inner join  products using(product_id) INNER JOIN  ratings  USING(product_id) inner join shops using(shop_id) inner join product_category using(category_id) where shop_id='%s'  ORDER BY rate DESC "%(shop_id)
		print("search by ratinggggggggggggggggggggg__________________________",q)
		res=select(q)
		# print("heelooooooooam here lattiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiii",res)


		l=[]
		if res:
			for i in res:
				val=i['product_id']
				qr="SELECT  AVG(`rate`) AS rate FROM `ratings` WHERE `product_id`='%s'"%(val)
				result=select(qr)
				if result[0]['rate'] is not None:
					print("my resultxxxxxxxxxxxxxxx",result)
					l.append({"shop_id":i["shop_id"],"product_id":i["product_id"],"product_name":i['product_name'],"quantity":i['quantity'],"image":i['image'],"price":i['price'],"details":i['details'],"rate":result[0]['rate']})
				else:
					l.append({"shop_id":i["shop_id"],"product_id":i["product_id"],"product_name":i['product_name'],"quantity":i['quantity'],"image":i['image'],"price":i['price'],"details":i['details'],"rate":"0"})

	if i:
		data['status']="success"
		data['method']="User_view_bio_products"
		data['data']=l
		
	else:
		data['status']="failed"
		data['method']="User_view_bio_products"
	return demjson.encode(data)



@api.route('/User_view_bio_products')
def User_view_bio_products():
	data={}
	shop_id=request.args['shop_id']
	lati=request.args['lati']
	logi=request.args['logi']
	if shop_id =="0":
		# print(login_id)
		# q="SELECT * FROM `products` INNER JOIN `stocks` USING(`product_id`) inner join shops using(shop_id)"
		q="SELECT *,(3959 * ACOS ( COS ( RADIANS('%s') ) * COS( RADIANS( latitude) ) * COS( RADIANS( longitude ) - RADIANS('%s') ) + SIN ( RADIANS('%s') ) * SIN( RADIANS(latitude ) ))) AS user_distance  FROM shops inner join  `products` using(shop_id) INNER JOIN `stocks` USING (`product_id`) HAVING user_distance  <31.068 " % (lati,logi,lati)
		print(q,"myyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyy________________________________________")
		# print("myproduct",q)
		res=select(q)
		print("heelooooooooam here lattiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiii",res)
		l=[]
		if res:
			for i in res:
				val=i['product_id']
				qr="SELECT  AVG(`rate`) AS rate FROM `ratings` WHERE `product_id`='%s'"%(val)
				result=select(qr)
				if result[0]['rate'] is not None:
					print("my resultxxxxxxxxxxxxxxx",result)
					l.append({"shop_id":i["shop_id"],"product_id":i["product_id"],"product_name":i['product_name'],"quantity":i['quantity'],"image":i['image'],"price":i['price'],"details":i['details'],"rate":result[0]['rate']})
				else:
					l.append({"shop_id":i["shop_id"],"product_id":i["product_id"],"product_name":i['product_name'],"quantity":i['quantity'],"image":i['image'],"price":i['price'],"details":i['details'],"rate":"0"})

	else:
		# print(login_id)
		# q="SELECT * FROM `products` INNER JOIN `stocks` USING(`product_id`) inner join shops using(shop_id)"
		q="SELECT *,(3959 * ACOS ( COS ( RADIANS('%s') ) * COS( RADIANS( latitude) ) * COS( RADIANS( longitude ) - RADIANS('%s') ) + SIN ( RADIANS('%s') ) * SIN( RADIANS(latitude ) ))) AS user_distance  FROM shops inner join  `products` using(shop_id) INNER JOIN `stocks` USING (`product_id`) where shop_id='%s' HAVING user_distance  <31.068 " % (lati,logi,lati,shop_id)
		print(q,"myyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyy________________________________________")
		# print("myproduct",q)
		res=select(q)
		print("heelooooooooam here lattiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiii",res)
		l=[]
		if res:
			for i in res:
				val=i['product_id']
				qr="SELECT  AVG(`rate`) AS rate FROM `ratings` WHERE `product_id`='%s'"%(val)
				result=select(qr)
				if result[0]['rate'] is not None:
					print("my resultxxxxxxxxxxxxxxx",result)
					l.append({"shop_id":i["shop_id"],"product_id":i["product_id"],"product_name":i['product_name'],"quantity":i['quantity'],"image":i['image'],"price":i['price'],"details":i['details'],"rate":result[0]['rate']})
				else:
					l.append({"shop_id":i["shop_id"],"product_id":i["product_id"],"product_name":i['product_name'],"quantity":i['quantity'],"image":i['image'],"price":i['price'],"details":i['details'],"rate":"0"})

		
	if l: 
		data['status']='success'
		data['data']=l
		print("xxxxxxxxxxxxxxxyyyy",l)
	else:
		data['status']='failed'
	data['method']='User_view_bio_products'
	return str(data) 


@api.route('/Search_bio_products')
def Search_bio_products():
	data={}
	# print(login_id)
	shop_id=request.args['shop_id']
	pname=request.args['search_product']+'%'
	
	lati=request.args['lati']
	logi=request.args['logi']
	# print(login_id)
	if shop_id =="0":
		# q="SELECT * FROM `products` INNER JOIN `stocks` USING(`product_id`) inner join shops using(shop_id)"
		q="SELECT *,(3959 * ACOS ( COS ( RADIANS('%s') ) * COS( RADIANS( latitude) ) * COS( RADIANS( longitude ) - RADIANS('%s') ) + SIN ( RADIANS('%s') ) * SIN( RADIANS(latitude ) ))) AS user_distance  FROM shops inner join  `products` using(shop_id) INNER JOIN `stocks` USING (`product_id`) where  product_name like '%s' HAVING user_distance  <31.068 " % (lati,logi,lati,pname)
		# q="SELECT * FROM `products` INNER JOIN `stocks` USING(`product_id`) inner join shops using(shop_id) where product_name like '%s' "%(pname)
		res=select(q)
		# print(res)
		l=[]
		if res:
			for i in res:
				val=i['product_id']
				qr="SELECT  AVG(`rate`) AS rate FROM `ratings` WHERE `product_id`='%s'"%(val)
				result=select(qr)
				if result[0]['rate'] is not None:
					print("my resultxxxxxxxxxxxxxxx",result)
					l.append({"shop_id":i["shop_id"],"product_id":i["product_id"],"product_name":i['product_name'],"quantity":i['quantity'],"image":i['image'],"price":i['price'],"details":i['details'],"rate":result[0]['rate']})
				else:
					l.append({"shop_id":i["shop_id"],"product_id":i["product_id"],"product_name":i['product_name'],"quantity":i['quantity'],"image":i['image'],"price":i['price'],"details":i['details'],"rate":"0"})
	else:
		# q="SELECT * FROM `products` INNER JOIN `stocks` USING(`product_id`) inner join shops using(shop_id)"
		q="SELECT *,(3959 * ACOS ( COS ( RADIANS('%s') ) * COS( RADIANS( latitude) ) * COS( RADIANS( longitude ) - RADIANS('%s') ) + SIN ( RADIANS('%s') ) * SIN( RADIANS(latitude ) ))) AS user_distance  FROM shops inner join  `products` using(shop_id) INNER JOIN `stocks` USING (`product_id`) where shop_id='%s' and  product_name like '%s' HAVING user_distance  <31.068 " % (lati,logi,lati,shop_id,pname)
		# q="SELECT * FROM `products` INNER JOIN `stocks` USING(`product_id`) inner join shops using(shop_id) where product_name like '%s' "%(pname)
		res=select(q)
		# print(res)
		l=[]
		if res:
			for i in res:
				val=i['product_id']
				qr="SELECT  AVG(`rate`) AS rate FROM `ratings` WHERE `product_id`='%s'"%(val)
				result=select(qr)
				if result[0]['rate'] is not None:
					print("my resultxxxxxxxxxxxxxxx",result)
					l.append({"shop_id":i["shop_id"],"product_id":i["product_id"],"product_name":i['product_name'],"quantity":i['quantity'],"image":i['image'],"price":i['price'],"details":i['details'],"rate":result[0]['rate']})
				else:
					l.append({"shop_id":i["shop_id"],"product_id":i["product_id"],"product_name":i['product_name'],"quantity":i['quantity'],"image":i['image'],"price":i['price'],"details":i['details'],"rate":"0"})
	

	if l:		
		data['status']='success'
		data['data']=l
	else:
		data['status']='failed'
	data['method']='User_view_bio_products'
	return str(data)


@api.route('/User_view_product_details')
def User_view_product_details():
	data={}
	product_id=request.args['product_id']
	q="SELECT * FROM `products`INNER JOIN `stocks` USING(`product_id`)  where product_id='%s'"%(product_id)
	res=select(q)
	if res:
		data['data']=res
		data['status']='success'
	else:
		data['status']='failed'
	data['method']='User_view_product_details'
	return str(data)

@api.route('/User_buy_product',methods=['get','post'])
def User_buy_product():
	data={}
	login_id=request.args['login_id']
	product_id=request.args['product_id']

	q="SELECT * FROM `products` WHERE products_id='%s'"%(product_id)
	res=select(q)
	if res:
		
		qq="INSERT INTO `order_master` VALUES (null,(SELECT user_id FROM `user` WHERE login_id='%s'),'%s',curdate(),'Ordered')"%(login_id,res[0]['amount'])
		id=insert(qq)
		q1="INSERT INTO `order_child` VALUES (null,'%s','%s','1','%s')"%(id,product_id,res[0]['amount'])
		insert(q1)
		q2="INSERT INTO `od_payment`(`od_payment_id`, `om_id`, `amount`, `date`, `status`) VALUES (null,'%s','%s',curdate(),'Paid')"%(id,res[0]['amount'])
		insert(q2)
		qu="UPDATE `products` SET `stock`=stock-'1' WHERE products_id='%s'"%(product_id)
		update(qu)
		data['status']='success'
	else:
		data['status']="out of stock"
	data['method']='User_buy_product'
	return str(data)


@api.route('/User_add_to_cart')
def User_add_to_cart():
	data={}
	login_id=request.args['login_id']
	product_id=request.args['product_id']
	shop_ids=request.args['shop_ids']
	q="SELECT * FROM `products` WHERE product_id='%s'"%(product_id)
	re=select(q)
	q="select * from order_master where user_id=(SELECT user_id FROM `users` WHERE login_id='%s') and order_status='Pending'"%(login_id)
	res=select(q)
	if res:
		q="select * from order_details where product_id='%s' and order_master_id='%s'"%(product_id,res[0]['order_master_id'])
		ress=select(q)
		if not ress:
			q1="INSERT INTO `order_details` VALUES (null,'%s','%s','1','%s')"%(res[0]['order_master_id'],product_id,re[0]['price'])
			insert(q1)
			qa="update order_master set total=total+'%s' where order_master_id='%s'"%(re[0]['price'],res[0]['order_master_id'])
			update(qa)
			data['status']='success'
		else:
			data['status']="Already Carted"
	else:
		qq="INSERT INTO `order_master` VALUES (null,(SELECT user_id FROM `users` WHERE login_id='%s'),'%s',curdate(),'%s','Pending','image')"%(login_id,shop_ids,re[0]['price'])
		id=insert(qq)
		q1="INSERT INTO `order_details` VALUES (null,'%s','%s','1','%s')"%(id,product_id,re[0]['price'])
		insert(q1)
		
		data['status']='success'
	data['method']='User_add_to_cart'
	return str(data)


@api.route('/User_view_cart',methods=['get','post'])
def User_view_cart():
	data={}
	
	log_id=request.args['log_id']
	q="SELECT *,order_details.amount as om_amount FROM `order_master` inner join order_details USING (order_master_id) INNER JOIN products using(product_id) where user_id=(SELECT user_id from users where login_id='%s')  and order_master.order_status='Pending'"%(log_id)
	print(q)
	ress=select(q)
	# print("resssssssssssssssssss",ress)
	if ress:
		data['status']='success'
		data['data']=ress
	else:
		data['status']="failed"
	data['method']='User_view_cart'
	return str(data)




@api.route('/User_increment_cart')
def User_increment_cart():
	data={}
	oc_id=request.args['oc_id']
	print("oc_id : ",oc_id)
	newQuantity=request.args['newQuantity']
	itemAmount=request.args['itemAmount']
	print(itemAmount,"piiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiii")
	user_id=request.args['user_id']
	om_ID=request.args['om_ID']
	product_Price=request.args['product_Price']

	q="select * from order_details inner join products using(product_id) where `order_details_id`='%s'"%(oc_id)
	print(q)
	res2=select(q)
	if res2:
		product_amount=res2[0]['price']
		print("proamounttttttttttttttttttttttttttttttt",product_amount)

	q="UPDATE `order_details` SET `quantity`=`quantity`+1,amount=amount+'%s'  WHERE `order_details_id`='%s'"%(product_Price,oc_id)
	update(q)

	q="UPDATE `order_master` SET `total`=`total`+'%s' WHERE `order_master_id`='%s'"%(product_Price,om_ID)
	update(q)



	q="select * from order_details where quantity='0' and  `order_details_id`='%s'"%(oc_id)
	val=select(q)
	if val:
		q="delete from order_details where order_details_id='%s'"%(oc_id)
		delete(q)

	q="select * from order_master where total='0' and order_status='pending'"
	val=select(q)
	if val:
		q="delete from order_master where order_master_id='%s'"%(om_ID)
		delete(q)
	data['method']='User_increment_cart'
	return str(data)



@api.route('/User_decrement_cart')
def User_decrement_cart():
	data={}
	oc_id=request.args['oc_id']
	print("oc_id : ",oc_id)
	newQuantity=request.args['newQuantity']
	itemAmount=request.args['itemAmount']
	print(itemAmount,"hooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooo")
	user_id=request.args['user_id']
	om_ID=request.args['om_ID']

	q="select * from order_details where `order_details_id`='%s'"%(oc_id)
	print(q)
	res2=select(q)
	print("myres2",res2)
	product_Price=request.args['product_Price']


	# q="DELETE FROM `tbl_cart_child` WHERE `CC_ID`='%s'"%(orderdetails_id)
	# delete(q)

	q="UPDATE `order_details` SET `quantity`=`quantity`-1,`amount`=`amount`-'%s'  WHERE `order_details_id`='%s'"%(product_Price,oc_id)
	print("update1stsssssssssssssssssssssss11111111111111111111",q)
	update(q)

	q="UPDATE `order_master` SET `total`=`total`-'%s' WHERE `order_master_id`='%s'"%(product_Price,om_ID)
	print("update1stsssssssssssssssssssssss2222222222222222222222222222",q)
	update(q)


	q="select * from order_details where quantity='0' and  `order_details_id`='%s'"%(oc_id)
	val=select(q)
	if val:
		q="delete from order_details where order_details_id='%s'"%(oc_id)
		delete(q)

	q="select * from order_master where total='0' and order_status='pending'"
	val=select(q)
	if val:
		q="delete from order_master where order_master_id='%s'"%(om_ID)
		delete(q)
	data['method']='User_decrement_cart'
	return str(data)




@api.route('/User_remove_cart')
def User_remove_cart():
	data={}
	oc_id=request.args['oc_id']
	print("oc_id : ",oc_id)
	newQuantity=request.args['newQuantity']
	itemAmount=request.args['itemAmount']
	tt=float(newQuantity)*float(itemAmount)
	print(itemAmount)
	user_id=request.args['user_id']
	om_ID=request.args['om_ID']

	q="select * from order_details where `order_details_id`='%s'"%(oc_id)
	print(q)
	res2=select(q)

	# q="DELETE FROM `tbl_cart_child` WHERE `CC_ID`='%s'"%(orderdetails_id)
	# delete(q)
	q="DELETE FROM `order_details` WHERE `order_details_id`='%s'"%(oc_id)
	delete(q)
	# c="select * from tbl_cart_child inner join tbl_cart_master(CM_ID) where CC_ID='%s'"%(orderdetails_id)
	# res1=select(c)
	# price=res1[0]['']

	q="UPDATE `order_master` SET `total`=`total`-'%s' WHERE `order_master_id`='%s'"%(itemAmount,om_ID)
	update(q)

	q="select * from order_master where total='0' and order_status='pending'"
	val=select(q)
	if val:
		q="delete from order_master where order_master_id='%s'"%(om_ID)
		delete(q)

	data['method']='User_remove_cart'
	return str(data)

import datetime

@api.route('/User_buy_cart')
def User_buy_cart():
	data = {}
	log_id = request.args['log_id']
	om_ids = request.args['om_ids']
	pay_amount= request.args['amount']
	usernames= request.args['usernames']
	# q="SELECT * FROM login WHERE username='%s'" %(username)
	# res=select(q)
	# if len(res)>0:
	# 	data['status']='duplicate'
	# else:

	# Assuming you have a function to retrieve the user's first name, replace 'get_user_first_name' with the actual function
	my = "SELECT user_id,first_name,last_name FROM `users` WHERE login_id='%s'" % (log_id)
	print("xxxxxxxxxxxxxxx", my)
	user_info = select(my)  # Assuming this returns a list of user information
	if user_info:
		user_first_name = user_info[0]['first_name']  # Extract the first name from the result
		user_last_name = user_info[0]['last_name'] 
		print("cccccccccccccccccccccc", user_first_name)

    # Get the current date and time
	current_datetime = datetime.datetime.now()

	# Generate a unique filename for the QR code with the user's first name and current date/time
	qr_code_filename = "static/qr_code_product/"  + str(
	    om_ids)+ ".png"

	# Create the QR code with user information
	qr_code_data = f"{om_ids}"
	img = qrcode.make(qr_code_data)
	img.save(qr_code_filename)

	qa = "select * from order_details inner join order_master using(order_master_id) where order_master_id='%s'" % (
	om_ids)
	rt = select(qa)

	qq = "update order_master set order_status='Ordered',qrcode_image='%s' where order_master_id='%s'" % (
	qr_code_filename, om_ids)
	update(qq)

	q2 = "INSERT INTO `payment`(`payment_id`, `order_master_id`, `pay_amount`, `pay_date`, `pay_status`) VALUES (null,'%s','%s',curdate(),'Paid')" % (
	om_ids, rt[0]['total'])
	insert(q2)

	for i in rt:
		print("Pro : ", i['product_id'])
		print("Qty : ", i['quantity'])
		qu = "UPDATE `stocks` SET `quantity`=quantity-'%s' WHERE product_id='%s'" % (i['quantity'], i['product_id'])
		update(qu)
		data['status'] = 'success'
		data['method'] = 'User_buy_cart'
		return str(data)


@api.route('/User_view_my_orders')
def User_view_my_orders():
	data={}
	
	log_id=request.args['log_id']
	q="SELECT *,order_details.amount as om_amount,products.price as pamount FROM `order_master` inner join order_details USING (order_master_id) INNER JOIN products using(product_id) inner join payment using(order_master_id) where user_id=(SELECT user_id from users where login_id='%s')  and order_master.order_status !='Pending' order by order_master_id desc"%(log_id)
	print(q)
	res=select(q)
	print(res)
	if res:
		data['data']=res
		data['status']='success'
	else:
		data['status']='failed'
	data['method']='User_view_my_orders'
	return str(data)


@api.route('/User_view_sugectionproduct')
def User_view_sugectionproduct():
	data={}
	
	log_id=request.args['log_id']
	q="SELECT *,order_details.amount as om_amount,products.price as pamount FROM `order_master` inner join order_details USING (order_master_id) INNER JOIN products using(product_id) inner join payment using(order_master_id) where user_id=(SELECT user_id from users where login_id='%s')  and order_master.order_status !='Pending' order by order_master_id desc"%(log_id)
	print(q)
	res=select(q)
	print(res)
	if res:
		data['data']=res
		data['status']='success'
	else:
		data['status']='failed'
	data['method']='User_view_sugectionproduct'
	return str(data)


@api.route('/ViewOut')
def ViewOut():
	data={}
	
	log_id=request.args['log_id']
	out=request.args['out']
	# om_ids=request.args['om_id']
	q="SELECT *,order_details.amount as om_amount,products.price as pamount FROM `order_master` inner join order_details USING (order_master_id) INNER JOIN products using(product_id) inner join payment using(order_master_id) where user_id=(SELECT user_id from users where login_id='%s')  and order_master.order_status ='Delivered' AND `order_master_id`='%s'"%(log_id,out)
	print(q,"vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv")
	res=select(q)
	print(res)
	if res:
		data['data']=res
		data['out']=res
		data['status']='success'
	else:
		data['status']='failed'
	data['method']='ViewOut'
	return str(data)




@api.route('/User_add_product_suggections',methods=['get','post'])
def User_add_product_suggections():
	data={}
	product_id=request.args['product_id']
	loginid=request.args['loginid']
	complaint=request.args['complaint']
	q="select * from users where login_id='%s'"%(loginid)
	res1=select(q)
	q="insert into suggestions values(NULL,'%s','%s','%s')"%(res1[0]['user_id'],product_id,complaint)
	id=insert(q)
	if id:
		data['status']="success"
		data['method']="User_add_product_suggections"
		data['data']=id
		
	else:
		data['status']="failed"
		data['method']="User_add_product_suggections"
	return demjson.encode(data)



@api.route('/User_add_product_suggections_view',methods=['get','post'])
def User_add_product_suggections_view():
	data={}
	loginid=request.args['loginid']
	product_id=request.args['product_id']
	q="select * from users where login_id='%s'"%(loginid)
	res1=select(q)
	# q="select * from suggestions inner join products using(product_id) where user_id='%s' and product_id='%s'"%(res1[0]['user_id'],product_id)
	q="select * from suggestions inner join products using(product_id) where product_id='%s'"%(product_id)
	res=select(q)
	if res:
		data['status']="success"
		data['method']="User_add_product_suggections_view"
		data['data']=res
		
		
	else:
		data['status']="failed"
		data['method']="User_add_product_suggections_view"
	return demjson.encode(data)



@api.route('/User_view_delivery_status',methods=['get','post'])
def User_view_delivery_status():
	data={}
	loginid=request.args['loginid']
	# product_id=request.args['product_id']
	q="select * from users where login_id='%s'"%(loginid)
	res1=select(q)
	# q="SELECT *,order_details.amount AS om_amount,products.price AS pamount FROM `order_master` INNER JOIN order_details USING (order_master_id) INNER JOIN products USING(product_id) INNER JOIN payment USING(order_master_id) INNER JOIN `delivery` USING(`order_master_id`) INNER JOIN `delivery_boys` USING (`boy_id`) WHERE user_id=(SELECT user_id FROM users WHERE login_id='%s')  AND order_master.order_status !='Pending' ORDER BY order_master_id DESC"%(loginid)
	q="SELECT *,order_details.amount AS om_amount,products.price AS pamount FROM `order_master` INNER JOIN order_details USING (order_master_id) INNER JOIN products USING(product_id) INNER JOIN payment USING(order_master_id) INNER JOIN `delivery` USING(`order_master_id`) INNER JOIN `delivery_boys` USING (`boy_id`) WHERE user_id=(SELECT user_id FROM users WHERE login_id='%s')  AND order_master.order_status = 'Pickedup' ORDER BY order_master_id DESC"%(loginid)
	res=select(q)
	if res:
		data['status']="success"
		data['method']="User_view_delivery_status"
		data['data']=res
		
	else:
		data['status']="failed"
		data['method']="User_view_delivery_status"
	return demjson.encode(data)





@api.route('/userviewprofile/')
def userviewprofile():
	data={}
	log=request.args['login_id']
	q="SELECT * from users where login_id='%s' "%(log)
	res=select(q)
	if res:
		data['status']='success'
		data['data']=res
		data['method']='userviewprofile'
	else:
		data['status']='failed'
		data['method']='userviewprofile'
	return str(data)

@api.route('/userupprof')
def userupprof():
	data={}
	fname = request.args['fname']
	lname = request.args['lname']
	place= request.args['place']
	mail = request.args['email']
	phn = request.args['phone']
	# print(phn)
	logid=request.args['logid']
	q="update users set first_name='%s',last_name='%s', place='%s',phone='%s',email='%s' where login_id='%s' "%(fname,lname,place,phn,mail,logid)
	update(q)
	data['status']='success'
	data['method']='userupprof'
	return str(data)