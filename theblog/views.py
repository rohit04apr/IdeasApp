from django.shortcuts import render, get_object_or_404
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from . models import Post, Category, Comment
from .forms import PostForm, EditForm, CommentForm
from django.urls import reverse_lazy, reverse
from django.http import HttpResponseRedirect

# def home(request):
#     return render(request, 'home.html', {})

def LikeView(request, pk):
    post = get_object_or_404(Post, id=request.POST.get('post_id'))
    liked = False
    if post.likes.filter(id=request.user.id).exists():
        post.likes.remove(request.user)
        liked = False
    else:
        post.likes.add(request.user)
        liked = True
        
    return HttpResponseRedirect(reverse('article-detail', args=[str(pk)]))

class HomeView(ListView):
    model = Post
    template_name = 'home.html'
    # ordering = ['-likes']
    
    def get_context_data(self, *args, **kwargs):
        cat_menu = Category.objects.all()
        context = super(HomeView, self).get_context_data(*args, **kwargs)
        
        # post_menu = Post.objects.all()
        # post_menu_count = Post.objects.count()
        
        # print("post_menu ::", post_menu)
        # print("post_menu_count ::", type(post_menu_count))
        
        # for i in int(post_menu_count):
        #     print('8888888')
        #     print(i)
        #     # stuff = get_object_or_404(Post, id=i)
        #     # total_likes = stuff.total_likes()
        #     # context["total_likes"][i] = total_likes
        
        context["cat_menu"] = cat_menu
        # context["total_likes"] = total_likes
        
        # print("CONTEXT ::", context["total_likes"])
        
        return context
    
class ArticleDetailView(DetailView):
    model = Post
    template_name = 'article_details.html'
    
    def get_context_data(self, *args, **kwargs):
        cat_menu = Category.objects.all()
        context = super(ArticleDetailView, self).get_context_data(*args, **kwargs)
        
        stuff = get_object_or_404(Post, id=self.kwargs['pk'])
        total_likes = stuff.total_likes()
        
        liked = False
        if stuff.likes.filter(id=self.request.user.id).exists():
            liked = True
        
        context["cat_menu"] = cat_menu
        context["total_likes"] = total_likes
        context["liked"] = liked
        return context
    
class AddPostView(CreateView):
    model = Post
    form_class = PostForm
    template_name = 'add_ideas.html'
    # fields = '__all__'
    # fields = ('title', 'body')
    
class AddCommentView(CreateView):
    model = Comment
    form_class = CommentForm
    template_name = 'add_comment.html'
    def form_valid(self, form):
        form.instance.post_id = self.kwargs['pk']
        return super().form_valid(form)
    
    # fields = '__all__'
    # success_url = reverse_lazy('article-detail', kwargs={'pk': form.instance.post_id})

    def get_success_url(self):
        # Redirect to the detail view of the updated object
        return reverse_lazy('article-detail', kwargs={'pk': self.kwargs['pk']})
    
class AddCatergoryView(CreateView):
    model = Category
    template_name = 'add_catergory.html'
    fields = '__all__'
    
def CategoryView(request, cats):
    category_posts = Post.objects.filter(category=cats)
    return render(request, 'categories.html', {'cats': cats.title() , 'category_posts': category_posts})

def CategoryListView(request):
    cat_menu_list = Category.objects.all()
    return render(request, 'category_list.html', {'cat_menu_list': cat_menu_list})
    
class UpdatePostView(UpdateView):
    model = Post
    form_class = EditForm
    template_name = 'update_post.html'
    # fields = ['title', 'title_tag', 'body']
    
class DeletePostView(DeleteView):
    model = Post
    # form_class = EditForm
    template_name = 'delete_post.html'
    success_url = reverse_lazy('home')