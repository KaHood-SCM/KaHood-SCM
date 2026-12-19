<?php

// Order numbers repeat across stores. Resolve one unambiguous cashier on every request.
function orderStore(mysqli $conn): int
{
    if (($_SESSION['loggedin'] ?? false) !== true || empty($_SESSION['userName']) || isset($_SESSION['admin'])) {
        return 0;
    }

    $result = $conn->execute_query(
        'SELECT storeID FROM kahoodtracker_cashier WHERE userName = ? LIMIT 2',
        [$_SESSION['userName']]
    );
    return $result->num_rows === 1 ? (int) $result->fetch_column() : 0;
}
