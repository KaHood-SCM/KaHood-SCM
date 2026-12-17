<?php
// Lints every PHP file under public/, app/ and database/ (no database needed).
$root = dirname(__DIR__, 2);
$failed = 0;
$checked = 0;
foreach (['public', 'app', 'database'] as $dir) {
    foreach (new RecursiveIteratorIterator(new RecursiveDirectoryIterator("$root/$dir", FilesystemIterator::SKIP_DOTS)) as $file) {
        if ($file->getExtension() !== 'php') {
            continue;
        }
        $checked++;
        exec(PHP_BINARY . ' -l ' . escapeshellarg($file->getPathname()) . ' 2>&1', $out, $code);
        if ($code !== 0) {
            fwrite(STDERR, implode("\n", $out) . "\n");
            $failed++;
        }
        $out = [];
    }
}
if ($failed || !$checked) {
    fwrite(STDERR, "FAIL: $failed of $checked PHP files have syntax errors.\n");
    exit(1);
}
echo "PASS: $checked PHP files have valid syntax.\n";
