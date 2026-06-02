from main import app
import Category_op as cat
import cake_op as cake
import admin
import user


#--------------Category-------------------------#
app.add_url_rule("/addCategory",
                view_func=cat.addCategory,methods=["GET","POST"])
                
app.add_url_rule("/showAllCategories",
              view_func=cat.showAllCategories)

app.add_url_rule("/editCategory/<cid>",
                view_func= cat.editCategory,methods=["GET","POST"])

app.add_url_rule("/deleteCategory/<cid>",view_func=cat.deleteCategory,methods=["GET","POST"])                


#---------------Cake-------------------------#
app.add_url_rule("/addCake",view_func=cake.addCake,methods=["GET","POST"])

app.add_url_rule("/showAllCakes",
              view_func=cake.showAllCakes)


#--------------Admin---------------
app.add_url_rule("/adminLogin",view_func=admin.adminLogin,methods=["GET","POST"])

app.add_url_rule("/adminDashboard",view_func=admin.adminDashboard)

app.add_url_rule("/adminLogout",view_func=admin.adminLogout)

#-----------User-------------------
app.add_url_rule("/",view_func= user.homepage)
app.add_url_rule("/ViewCakes/<cid>",view_func= user.ViewCakes)
app.add_url_rule("/ViewDetails/<cakeid>",view_func= user.ViewDetails,methods=["GET","POST"])

app.add_url_rule("/signup",view_func=user.signup,methods=["GET","POST"])

app.add_url_rule("/login",view_func=user.login,methods=["GET","POST"])

app.add_url_rule("/logout",view_func=user.logout,methods=["GET","POST"])

app.add_url_rule("/cart",view_func=user.showCart)