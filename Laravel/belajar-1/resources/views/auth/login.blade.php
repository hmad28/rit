<style>
    * {
        font-family: Arial, sans-serif;   }
    form {
        max-width: 300px;
        margin: auto;
        padding: 20px;
        border: 1px solid #ccc;
        border-radius: 5px;
    }
    label {
        display: block;
        margin-bottom: 5px;
    }
    input[type="email"],
    input[type="password"] {
        width: 100%;
        padding: 8px;
        margin-bottom: 10px;
        border: 1px solid #ccc;
        border-radius: 4px;
    } 
</style>
<form action="{{ route('login') }}" method="POST">
    @csrf
    <div>
        <label for="email">Email:</label>
        <input type="email" name="email" id="email">
    </div>
    @error('email')
        <div style="color: red;">{{ $message }}</div>   
    @enderror
    <div>
        <label for="password">Password:</label>
        <input type="password" name="password" id="password">
    </div>
    @error('password')
        <div style="color: red;">{{ $message }}</div>   
    @enderror
    <button type="submit">Login</button>
</form>