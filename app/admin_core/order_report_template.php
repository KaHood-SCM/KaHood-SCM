<!doctype html>
<html lang="en">
<head>
    <meta charset="utf-8">
    <title>KaHood order report</title>
    <style>
        body { font: 10pt "DejaVu Sans"; color: #172554; }
        h1 { margin-bottom: 4pt; font-size: 18pt; }
        p { margin: 0 0 16pt; color: #475569; }
        table { border-collapse: collapse; table-layout: fixed; width: 100%; }
        th, td { padding: 6pt; text-align: left; overflow-wrap: break-word; }
        th { background: #1e40af; color: white; }
        td { border-bottom: 1px solid #e2e8f0; }
        .number { text-align: right; }
        .subtotal { background: #eff6ff; font-weight: bold; }
    </style>
</head>
<body>
<h1>KaHood order report</h1>
<p>Store #<?= $storeID ?> &nbsp; | &nbsp; Orders: <?= count($orders) ?> &nbsp; | &nbsp; Generated <?= gmdate('Y-m-d H:i') ?> UTC</p>
<table>
    <thead><tr>
        <th style="width:15%">Order</th><th style="width:32%">Item</th>
        <th class="number" style="width:10%">Qty</th><th style="width:19%">Status</th>
        <th class="number" style="width:24%">Total (RM)</th>
    </tr></thead>
    <tbody>
    <?php foreach ($orders as $id => $items): ?>
        <?php foreach ($items as $item): ?>
            <tr>
                <td>#<?= $id ?></td><td><?= htmlspecialchars($item['food']) ?></td>
                <td class="number"><?= $item['qty'] ?></td><td><?= htmlspecialchars($item['status']) ?></td>
                <td class="number"><?= number_format($item['total'], 2) ?></td>
            </tr>
        <?php endforeach; ?>
        <tr class="subtotal">
            <td colspan="2">Order #<?= $id ?> total</td>
            <td class="number"><?= array_sum(array_column($items, 'qty')) ?></td><td></td>
            <td class="number"><?= number_format(array_sum(array_column($items, 'total')), 2) ?></td>
        </tr>
    <?php endforeach; ?>
    </tbody>
</table>
</body>
</html>
