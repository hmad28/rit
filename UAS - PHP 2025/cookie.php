<?php
// Membuat cookie bernama "user" dengan nilai "Messi"
setcookie("user", "Messi");
echo "Cookie telah diset!";
?>

<?php
session_start();
echo $_SESSION["user"] = "Messi";
?>
