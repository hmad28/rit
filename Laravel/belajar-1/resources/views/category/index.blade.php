<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <meta http-equiv="X-UA-Compatible" content="ie=edge">
    <title>Document</title>
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.7/dist/css/bootstrap.min.css" rel="stylesheet" integrity="sha384-LN+7fdVzj6u52u30Kp6M/trliBMCMKTyK833zpbD+pXdCLuTusPj697FH4R/5mcr" crossorigin="anonymous">
</head>
<body class="p-5">
    @if (session('success'))
        <div style="background-color: green; color:white; padding: 10px; border-radius: 5px">{!! session('success') !!}</div>
    @endif
    <a href="{{ route('categories.create') }}" style="margin-top: 30px">
        create new category
    </a>
    <table class="table table-striped table-bordered table-hover" style="margin-top: 20px">
        <thead>
            <tr>
                <th style="font-family: arial">ID</th>
                <th style="font-family: arial">Name</th>
                <th style="font-family: arial">Edit</th>
                <th style="font-family: arial">Delete</th>
            </tr>
        </thead>
        @foreach ($data as $item)
            <tr style="font-family: arial">
                <td>
                    {{ $data->firstItem() + $loop->index }}
                </td>
                <td>
                    <a href="{{ route('categories.show', $item->id) }}" style="text-decoration: none; color:green;">{{ $item->name }}</a>
                </td>
                <td>
                    <a href="{{ route('categories.edit', $item->id) }}" style="text-decoration: none; color:blue;">edit</a>
                </td>
                <td>
                    <form action="{{ route('categories.destroy', $item->id) }}" method="post" style="display: inline;">
                        @csrf
                        @method('DELETE')
                        <button type="submit">Destroy</button>
                    </form>
                </td>
            </tr>
        @endforeach
    </table>
    <div>
        {{ $data->links() }}
    </div>
</body>
</html>
