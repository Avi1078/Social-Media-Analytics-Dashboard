from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.db.models import Count, Q
from django.db.models.functions import ExtractMonth

from posts.models import Post, Like, Comment
from departments.models import Department


# =========================================================
# HOME PAGE
# =========================================================

def home(request):
    return render(
        request,
        "home.html"
    )


# =========================================================
# DASHBOARD PAGE
# =========================================================

@login_required(login_url="login")
def analytics_dashboard(request):

    # -------------------------
    # Basic Statistics
    # -------------------------

    users = User.objects.count()
    posts = Post.objects.count()
    likes = Like.objects.count()
    comments = Comment.objects.count()

    # -------------------------
    # Search & Department Filter
    # -------------------------

    search = request.GET.get("search", "")
    department = request.GET.get("department", "")

    recent_posts = (
        Post.objects
        .select_related(
            "user",
            "department"
        )
        .annotate(
            total_likes=Count(
                "like",
                distinct=True
            ),
            total_comments=Count(
                "comment",
                distinct=True
            )
        )
    )

    # Search
    if search:

        recent_posts = recent_posts.filter(
            Q(caption__icontains=search) |
            Q(user__username__icontains=search)
        )

    # Department filter
    if department:

        recent_posts = recent_posts.filter(
            department__id=department
        )

    # Latest 10 posts
    recent_posts = (
        recent_posts
        .order_by("-created_at")[:10]
    )

    # -------------------------
    # Department List
    # -------------------------

    departments = Department.objects.all()


    # -------------------------
    # Department Chart
    # -------------------------

    department_queryset = (
        Department.objects
        .annotate(
            total_posts=Count(
                "post",
                distinct=True
            )
        )
        .order_by("department_name")
    )

    department_names = [
        department.department_name
        for department in department_queryset
    ]

    department_posts = [
        department.total_posts
        for department in department_queryset
    ]


    # -------------------------
    # Top Active Users
    # -------------------------

    top_users_queryset = (
        User.objects
        .annotate(
            posts_count=Count(
                "post",
                distinct=True
            )
        )
        .order_by("-posts_count")[:5]
    )

    top_users = []

    max_posts = 1

    if top_users_queryset.exists():

        max_posts = (
            top_users_queryset.first().posts_count or 1
        )

    for user in top_users_queryset:

        top_users.append({

            "name": user.username,

            "posts": user.posts_count,

            "progress": int(
                (user.posts_count / max_posts) * 100
            )

        })


    # -------------------------
    # Monthly Post Activity
    # -------------------------

    month_names = [
        "Jan",
        "Feb",
        "Mar",
        "Apr",
        "May",
        "Jun",
        "Jul",
        "Aug",
        "Sep",
        "Oct",
        "Nov",
        "Dec"
    ]

    monthly_queryset = (
        Post.objects
        .annotate(
            month=ExtractMonth("created_at")
        )
        .values("month")
        .annotate(
            total=Count("id")
        )
        .order_by("month")
    )

    monthly_posts = [0] * 12

    for item in monthly_queryset:

        if item["month"]:

            monthly_posts[
                item["month"] - 1
            ] = item["total"]


    # -------------------------
    # Dashboard Context
    # -------------------------

    context = {

        # Statistics
        "users": users,
        "posts": posts,
        "likes": likes,
        "comments": comments,

        # Recent Posts
        "recent_posts": recent_posts,

        # Search / Filter
        "departments": departments,
        "search": search,

        # Department Chart
        "department_names": department_names,
        "department_posts": department_posts,

        # Monthly Chart
        "months": month_names,
        "monthly_posts": monthly_posts,

        # Top Users
        "top_users": top_users,
    }

    return render(
        request,
        "dashboard.html",
        context
    )


# =========================================================
# SEPARATE ANALYTICS PAGE
# =========================================================

@login_required(login_url="login")
def analytics_page(request):

    # -------------------------
    # Statistics
    # -------------------------

    users = User.objects.count()
    posts = Post.objects.count()
    likes = Like.objects.count()
    comments = Comment.objects.count()


    # -------------------------
    # Department Performance
    # -------------------------

    department_queryset = (
        Department.objects
        .annotate(
            total_posts=Count(
                "post",
                distinct=True
            )
        )
        .order_by("-total_posts")
    )

    department_names = [
        department.department_name
        for department in department_queryset
    ]

    department_posts = [
        department.total_posts
        for department in department_queryset
    ]


    # -------------------------
    # Monthly Post Activity
    # -------------------------

    month_names = [
        "Jan",
        "Feb",
        "Mar",
        "Apr",
        "May",
        "Jun",
        "Jul",
        "Aug",
        "Sep",
        "Oct",
        "Nov",
        "Dec"
    ]

    monthly_queryset = (
        Post.objects
        .annotate(
            month=ExtractMonth("created_at")
        )
        .values("month")
        .annotate(
            total=Count("id")
        )
        .order_by("month")
    )

    monthly_posts = [0] * 12

    for item in monthly_queryset:

        if item["month"]:

            monthly_posts[
                item["month"] - 1
            ] = item["total"]


    # -------------------------
    # Top Active Users
    # -------------------------

    top_users_queryset = (
        User.objects
        .annotate(
            posts_count=Count(
                "post",
                distinct=True
            )
        )
        .order_by("-posts_count")[:5]
    )

    top_users = []

    max_posts = 1

    if top_users_queryset.exists():

        max_posts = (
            top_users_queryset.first().posts_count or 1
        )

    for user in top_users_queryset:

        top_users.append({

            "name": user.username,

            "posts": user.posts_count,

            "progress": int(
                (user.posts_count / max_posts) * 100
            )

        })


    # -------------------------
    # Most Active Department
    # -------------------------

    most_active_department = (
        Department.objects
        .annotate(
            total_posts=Count(
                "post",
                distinct=True
            )
        )
        .order_by("-total_posts")
        .first()
    )


    # -------------------------
    # Most Liked Post
    # -------------------------

    most_liked_post = (
        Post.objects
        .annotate(
            total_likes=Count(
                "like",
                distinct=True
            )
        )
        .order_by("-total_likes")
        .first()
    )


    # -------------------------
    # Most Commented Post
    # -------------------------

    most_commented_post = (
        Post.objects
        .annotate(
            total_comments=Count(
                "comment",
                distinct=True
            )
        )
        .order_by("-total_comments")
        .first()
    )


    # -------------------------
    # Analytics Context
    # -------------------------

    context = {

        # Statistics
        "users": users,
        "posts": posts,
        "likes": likes,
        "comments": comments,

        # Department
        "department_names": department_names,
        "department_posts": department_posts,

        # Monthly
        "months": month_names,
        "monthly_posts": monthly_posts,

        # Top Users
        "top_users": top_users,

        # Most Active Department
        "most_active_department":
            most_active_department,

        # Most Liked Post
        "most_liked_post":
            most_liked_post,

        # Most Commented Post
        "most_commented_post":
            most_commented_post,
    }


    return render(
        request,
        "analytics.html",
        context
    )
