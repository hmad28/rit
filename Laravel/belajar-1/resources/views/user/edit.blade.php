<form action="{{ route('users.update', Auth::id()) }}" method="POST">
    @csrf
    @method('PUT')
    <input type="text" name="name" value="{{ $user->name }}" placeholder="Name" style="padding: 5px; display:block; margin-bottom: 5px;">
    @error('name')
        <div style="margin-bottom: 5px; color:red;">{{ $message }}</div>
    @enderror
    <input type="text" name="email" value="{{ $user->email }}" placeholder="Email" style="padding: 5px; display:block; margin-bottom: 5px;">
    @error('name')
        <div style="margin-bottom: 5px; color:red;">{{ $message }}</div>
    @enderror
    <input type="password" name="password" placeholder="Password" style="padding: 5px; display:block; margin-bottom: 5px;">
    @error('name')
        <div style="margin-bottom: 5px; color:red;">{{ $message }}</div>
    @enderror
    <button type="susbmit" style="padding: 5px; display:block; margin-bottom: 5px;">Update Account</button>
</form>
