<?php 
if (!isset($_GET["page"])) {
  header("Location: /index.php?page=upload.php");
  die();
}

include($_GET["page"]);