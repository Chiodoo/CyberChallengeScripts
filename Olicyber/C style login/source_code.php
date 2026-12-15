 <?php

include_once('./secrets.php');

if (isset($_GET['source'])) {
  highlight_file(__FILE__);
  return;
}
?>

<html>

<head>
  <title>C style login</title>
  <link rel="stylesheet" type="text/css" href="style.css">
</head>

<body>
  <div class="log-form">
    <div>
      <a href="/?source">Source code</a><br />
      <?php
      if (isset($_POST['password'])) {
        if (strcmp($_POST['password'], $password) == 0) {
          echo $FLAG;
        } else {
          echo '<br />Wrong Password<br /><br />';
        }
      }
      ?>
    </div>
    <h2>Login</h2>
    <form method="POST">
      <input type="password" name="password" placeholder="password" />
      <button type="submit" class="btn">Login</button>
    </form>
  </div>
</body>

</html> 