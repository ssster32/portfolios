def can_use_dashboard(user):
    return user.is_authenticated and user.is_staff


def can_view_post(user, post):
    if post.is_public:
        return True
    if not user.is_authenticated:
        return False
    return user == post.author or can_use_dashboard(user)


def can_create_post(user):
    return user.is_authenticated


def can_edit_post(user, post):
    if not user.is_authenticated:
        return False
    return user == post.author or can_use_dashboard(user)


def can_delete_post(user, post):
    return can_edit_post(user, post)
