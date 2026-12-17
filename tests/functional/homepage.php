<?php

ob_start();
require __DIR__ . '/../../public/index.php';
$page = ob_get_clean();

if (!str_contains($page, '<h1>KaHood Tracker</h1>')) {
    fwrite(STDERR, "FAIL: The homepage did not render the tracker heading.\n");
    exit(1);
}

echo "PASS: The tracker homepage renders.\n";
