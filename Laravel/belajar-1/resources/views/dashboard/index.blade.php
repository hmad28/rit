<div>
    <!-- The biggest battle is the war against ignorance. - Mustafa Kemal Atatürk -->
    <h1 class="text-2xl font-bold mb-4">Dashboard</h1>
    <p class="mb-4">Welcome to your dashboard! Here you can manage your account, view statistics, and access various features.</p>
</div>
<div class="">
    <form action="{{ route('logout') }}" method="POST">
        @csrf
        <button type="submit">Logout as {{ Auth::user()->email }}</button>
    </form>
</div>
<div class="">
    <a href="{{ route('categories.index') }}">Category</a>
</div>
<div class="">
    <a href="{{ route('users.edit', Auth::id()) }}">Edit Profile</a>
</div>