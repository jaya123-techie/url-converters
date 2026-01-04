from flask import Flask
app = Flask(__name__)

@app.route('/')
def home():
    return "<h1>Hello page</h1>"
'''
@app.route('/<int:id>')
def sample(id):
    print(type(id))
    multiple = id * 10
    return f"<h1>{multiple}</h1>"

@app.route('/<float:value>')
def sample1(value):
    response = int(value)
    return f"<h1>{response}</h1>"

@app.route('/<path:path_1>')
def path_fun(path_1):
    return f"<i><text-align:left><h1>loading {path_1}.....</h1></i>"

'''
products = {
    101: {"name": "Wireless Mouse", "price": 599},
    102: {"name": "Mechanical Keyboard", "price": 2499},
    103: {"name": "Gaming Headset", "price": 1999},
    104: {"name": "USB-C Hub", "price": 1299}
}

@app.route('/product/<int:product_id>')
def view_product(product_id):
    product = products.get(product_id)
    if product:
        return (f"product: {product_id}<br>"
                f"product_name: {product['name']}<br>"
                f"product_price: {product['price']}")
    
    else:
        return f"product with id {product_id} not found"

string = "electronics"

@app.route('/category/<string:category_name>')
def fun(category_name):
    string = category_name
    if string == "electronics":
        return f'''
- <i>Wireless Mouse<br></i>
- <i>Bluetooth Speaker<br></i>
- <i>Smart Watch<br></i>

'''
app.run()