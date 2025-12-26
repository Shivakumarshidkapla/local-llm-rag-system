<?php

// User input arrays
$userData = $_POST;
$config = $_GET;

// ❌ Rule 1: extract() on user input
extract($userData);

// ❌ Rule 2: Merging untrusted input into trusted config
$defaultConfig = [
    'theme' => 'light',
    'debug' => false
];
$appConfig = array_merge($defaultConfig, $config);

// ❌ Rule 3: Using user input as array index
$statusTypes = [
    'admin' => 'active',
    'guest' => 'inactive'
];
$status = $statusTypes[$_GET['type']];

// ❌ Rule 4: No existence check for array key
$email = $_POST['email'];

// ❌ Rule 5: Blind trust in nested user input
$role = $_POST['user']['role'];

// ❌ Rule 6: Dynamic variable creation from array
foreach ($_POST as $key => $value) {
    $$key = $value;
}

// ❌ Rule 7: Mixing indexed and associative arrays
$data = [];
$data[] = 'admin';
$data['role'] = 'user';

// ❌ Rule 8: Overwriting trusted array with user input
$settings = $_POST['settings'];

// ❌ Rule 9: Loose comparison on array values
if ($data['role'] == 'admin') {
    $access = true;
}

// ❌ Rule 10: Passing raw user input array to function
function processUser($input) {
    // processing user data
}
processUser($_POST);

?>

