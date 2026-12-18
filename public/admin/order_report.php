<?php

function reportError(int $status, string $message): never
{
    ob_end_clean();
    http_response_code($status);
    header('Content-Type: text/plain; charset=utf-8');
    exit($message);
}

ini_set('display_errors', '0');
ob_start();
try {
    require __DIR__ . '/../../database/connect.php';
    require __DIR__ . '/../../app/admin_core/order_store.php';
    header('Cache-Control: private, no-store');
    if ($_SERVER['REQUEST_METHOD'] !== 'POST') {
        header('Allow: POST');
        reportError(405, 'Use the Order Tracker to export orders.');
    }

    $storeID = orderStore($conn);
    $token = $_POST['token'] ?? null;
    if (!$storeID || !isset($_SESSION['reportKey']) || !is_string($token)
        || !hash_equals(hash_hmac('sha256', (string) $storeID, $_SESSION['reportKey']), $token)) {
        reportError(403, 'Sign in and reopen the Order Tracker.');
    }
    session_write_close();

    $ids = $_POST['orders'] ?? [];
    if (!is_array($ids) || !$ids || count($ids) > 100) {
        reportError(422, 'Select between 1 and 100 orders.');
    }
    foreach ($ids as $id) {
        if (!is_string($id) || !preg_match('/^[1-9][0-9]{0,9}$/D', $id) || (int) $id > 2147483647) {
            reportError(422, 'Invalid order selection.');
        }
    }
    $ids = array_values(array_unique($ids));
    $slots = implode(',', array_fill(0, count($ids), '?'));
    $result = $conn->execute_query(
        "SELECT orderID, food, qty, status, total FROM kahoodtracker_order
         WHERE storeID = ? AND orderID IN ($slots) ORDER BY orderID, id LIMIT 251",
        [$storeID, ...$ids]
    );
    if ($result->num_rows > 250) {
        reportError(422, 'Report exceeds 250 items. Select fewer orders.');
    }
    $orders = [];
    while ($row = $result->fetch_assoc()) {
        $orders[$row['orderID']][] = $row;
    }
    if (count($orders) !== count($ids)) {
        reportError(403, 'One or more orders are unavailable.');
    }

    require __DIR__ . '/../../vendor/autoload.php';
    $pdf = new Dompdf\Dompdf();
    $pdf->setPaper('A4');
    ob_clean();
    require __DIR__ . '/../../app/admin_core/order_report_template.php';
    $pdf->loadHtml(ob_get_contents(), 'UTF-8');
    $pdf->render();
    $bytes = $pdf->output();
} catch (Throwable $error) {
    error_log('Order report failed: ' . $error->getMessage());
    reportError(500, 'Could not generate the report. Please try again later.');
}

ob_end_clean();
header('Content-Type: application/pdf');
header('Content-Disposition: attachment; filename="kahood-orders-' . gmdate('Ymd-His') . '.pdf"');
echo $bytes;
