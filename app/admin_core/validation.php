<?php 


if (($_SESSION['loggedin'] ?? false) !== true || empty($_SESSION['userName']) || isset($_SESSION['admin'])) {

    echo"<script>alert('Please login to access'); window.location='../admin/login.php'</script>";
    exit();

}

?>
