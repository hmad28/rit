<form action="{{ route('categories.update', $category->id ) }}" method="post">
    @csrf
    @method("PUT")
    <input type="text" name="name" placeholder="Name" value="{{ $category->name }}">
    <button type="submit">Update</button>
</form>