from flask import Flask, request
from flask_restful import Resource, Api, reqparse

app = Flask(__name__)
api = Api(app)

posts = []
post_id_counter = 1

post_parser = reqparse.RequestParser()
post_parser.add_argument("title", type=str, required=True, help="Title is required")
post_parser.add_argument("content", type=str, required=True, help="Content is required")
post_parser.add_argument("author", type=str, required=False)


# -------- Resources --------
class PostListResource(Resource):
    def get(self):
        return {"posts": posts}, 200

    def post(self):
        global post_id_counter
        args = post_parser.parse_args()

        new_post = {
            "id": post_id_counter,
            "title": args["title"],
            "content": args["content"],
            "author": args.get("author", "Anonymous"),
        }
        posts.append(new_post)
        post_id_counter += 1
        return new_post, 201


class PostResource(Resource):
    def get(self, post_id):
        for post in posts:
            if post["id"] == post_id:
                return post, 200
        return {"message": "Post not found"}, 404

    def put(self, post_id):
        args = post_parser.parse_args()
        for post in posts:
            if post["id"] == post_id:
                post["title"] = args["title"]
                post["content"] = args["content"]
                post["author"] = args.get("author", post["author"])
                return post, 200
        return {"message": "Post not found"}, 404

    def delete(self, post_id):
        global posts
        posts = [post for post in posts if post["id"] != post_id]
        return {"message": "Post deleted"}, 200

api.add_resource(PostListResource, "/posts")
api.add_resource(PostResource, "/posts/<int:post_id>")


if __name__ == "__main__":
    app.run(debug=True)
