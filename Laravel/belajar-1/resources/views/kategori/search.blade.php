<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <meta http-equiv="X-UA-Compatible" content="ie=edge">
    <title>Document</title>
    <link rel="stylesheet" href="bootstrap.min.css">
    <link rel="stylesheet" href="style.css">
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css" rel="stylesheet">
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.7.2/css/all.min.css">
</head>
<body>
    <div class="container my-3">
        <div class="row">
            <div class="col-12">
                @error('error')
                    <div class="alert alert-danger">{{ $message }}</div>
                @enderror
                <form action="{{ route('result') }}" method="POST">
                    @csrf
                    <table class="table-hover table table-bordered">
                        <thead class=" table-dark">
                            <tr>
                                <th>ID</th>
                                <th>Name</th>
                            </tr>
                            <tr>
                                <th></th>
                                <th class="d-flex gap-1">
                                    <input type="text" name="name_of_category" placeholder="Search Kategori ..." class="form-control" style="width: 90%;">
                                    <button class="btn btn-primary text-center" style="width: 10%"><i class="fa-solid fa-magnifying-glass"></i></button>
                                </th>
                            </tr>
                        </thead>
                        <tbody>
                            @foreach ($data as $item)
                            <tr>
                                <td>{{ $loop->index+1 }}</td>
                                <td>{{ $item->name }}</td>
                            </tr>
                            @endforeach
                        </tbody>
                    </table>
                    <div>
                        {{ $data->links() }}
                    </div>
                </form>
            </div>
        </div>
    </div>
</body>
</html>