const express = require('express');
const app = express();
const port = 3000;

const dbConnectionString = "postgres://admin:SuperSecretPassword123@db.ecommerce.local/store";

app.get('/', (req, res) => {
  res.send('E-commerce API is running securely (eventually).');
});

app.listen(port, () => {
  console.log(`App listening at http://localhost:${port}`);
});