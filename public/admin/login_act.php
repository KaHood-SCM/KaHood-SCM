<?php

require __DIR__ . '/../../database/connect.php';

if (!isset($_POST['submit'])) {
    header('Location: login.php');
    exit;
}

// Do not carry a previous store, role or cart into a new login.
$_SESSION = [];
$userName = $_POST['userName'] ?? null;
$password = $_POST['password'] ?? null;

if (is_string($userName) && $userName !== '' && is_string($password) && $password !== '') {
    $result = $conn->execute_query(
        'SELECT userName, password FROM kahoodtracker_cashier WHERE userName = ? LIMIT 2',
        [$userName]
    );
    $cashier = $result->num_rows === 1 ? $result->fetch_assoc() : null;
    // The current schema stores the password verbatim. Compare exact bytes.
    if ($cashier && hash_equals($cashier['password'], $password) && session_regenerate_id(true)) {
        $_SESSION['loggedin'] = true;
        $_SESSION['userName'] = $cashier['userName'];
        header('Location: dashboard.php');
        exit;
    }
}

$_SESSION['login'] = "<div class='errorText text-center'>Username or Password did not match.</div>";
header('Location: login.php');
exit;
