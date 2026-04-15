<form action="{{ route('categories.store') }}" method="post">
    @csrf
    <input type="text" name="name" placeholder="title ...">
    @error('name')
        <small>{{ $message }}</small>
    @enderror
    <input type="submit" value="Save" name="submit">
</form>