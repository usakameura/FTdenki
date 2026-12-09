<?php
// F&T電気工事 お問い合わせフォーム送信（エックスサーバー用）
// ▼公開前に2か所を書き換えてください
$MAIL_TO   = 'info@example.com';   // 問い合わせを受け取るアドレス
$MAIL_FROM = 'info@example.com';   // 独自ドメインの送信元アドレス
// ▲ここまで

mb_language('Japanese');
mb_internal_encoding('UTF-8');

function back($ok) {
    header('Location: contact.html?sent=' . ($ok ? '1' : '0'));
    exit;
}
function field($key, $max) {
    $v = isset($_POST[$key]) ? trim((string)$_POST[$key]) : '';
    $v = str_replace("\0", '', $v);
    return mb_substr($v, 0, $max);
}

if ($_SERVER['REQUEST_METHOD'] !== 'POST') back(false);
if (field('website', 100) !== '') back(true);          // ボット対策（隠し項目に入力があれば破棄）

$name    = field('name', 100);
$tel     = field('tel', 30);
$email   = field('email', 200);
$area    = field('area', 100);
$service = field('service', 100);
$message = field('message', 3000);
$agree   = field('agree', 5);

if ($name === '' || $tel === '' || $area === '' || $message === '' || $agree !== '1') back(false);
if (!preg_match('/^[0-9０-９+\-ー－() ]{6,30}$/u', $tel)) back(false);
if ($email !== '' && !filter_var($email, FILTER_VALIDATE_EMAIL)) back(false);

// ヘッダーインジェクション対策
foreach ([$name, $tel, $email, $area, $service] as $v) {
    if (preg_match('/[\r\n]/', $v)) back(false);
}

$body  = "ホームページからお問い合わせがありました。\n\n";
$body .= "お名前：{$name}\n電話番号：{$tel}\nメール：{$email}\n作業場所：{$area}\nご相談内容：{$service}\n\n";
$body .= "症状・ご要望：\n{$message}\n\n";
$body .= "送信日時：" . date('Y-m-d H:i') . "\n";

$headers = "From: " . mb_encode_mimeheader('F&T電気工事 ホームページ') . " <{$MAIL_FROM}>";
if ($email !== '') $headers .= "\r\nReply-To: {$email}";

$ok = mb_send_mail($MAIL_TO, '【HP問い合わせ】' . $name . '様', $body, $headers, '-f' . $MAIL_FROM);

// 自動返信（メールアドレスが入力された場合のみ）
if ($ok && $email !== '') {
    $reply  = "{$name} 様\n\nF&T電気工事へお問い合わせいただき、ありがとうございます。\n";
    $reply .= "以下の内容で受け付けました。担当者より折り返しご連絡します。\n";
    $reply .= "お急ぎの場合はお電話（24時間受付）でご連絡ください。\n\n";
    $reply .= "----------------------------------------\n";
    $reply .= "作業場所：{$area}\nご相談内容：{$service}\n症状・ご要望：\n{$message}\n";
    $reply .= "----------------------------------------\n\nF&T電気工事\n";
    $rh = "From: " . mb_encode_mimeheader('F&T電気工事') . " <{$MAIL_FROM}>";
    mb_send_mail($email, '【F&T電気工事】お問い合わせを受け付けました', $reply, $rh, '-f' . $MAIL_FROM);
}
back($ok);
