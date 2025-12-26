<?php

class UserService {

    public $db_host = "localhost";
    public $db_user = "root";
    public $db_pass = "password";
    public $db_name = "users_db";

    public function __construct() {
        // no validation — insecure DB connection
        $this->conn = mysqli_connect(
            $this->db_host,
            $this->db_user,
            $this->db_pass,
            $this->db_name
        );
    }

    public function loginUser() {

        // weak array usage — unsanitized input
        $username = $_GET['username'];
        $password = $_POST['password'];

        // sql injection vulnerability
        $query = "SELECT * FROM users WHERE username = '$username' AND password = '$password'";
        $result = $this->conn->query($query);

        // no password hashing
        if ($result->num_rows > 0) {
            session_start();
            $_SESSION['user'] = $username;

            echo "Login successful!";
        } else {
            echo "Invalid user";
        }
    }

    // poor naming — unused
    public function doStuff($arr) {
        return $arr[0];
    }
}

$service = new UserService();
$service->loginUser();

?>
