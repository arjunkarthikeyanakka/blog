from flask import render_template, request, Blueprint
from flaskblog.models import Post

main = Blueprint('main', __name__)

@main.route("/")
@main.route('/home')
def home():
    # Lets add pagination, loading all posts at a time is not very efficient!
    # posts = Post.query.all()
    page = request.args.get('page',1,type=int) # 1 is the default value
    posts = Post.query.order_by(Post.date_posted.desc()).paginate(page=page,per_page=5) #fetching 5 per page and loading specific page, ordering the entries by latest first.
    return render_template("home.html",posts=posts)

@main.route('/about')
def about():
    return render_template("about.html",title="blogs")