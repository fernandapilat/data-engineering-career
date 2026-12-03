# Project AllBooks

AllBooks is an online bookstore MVP selling Casa do Código books. The project is in early development, with new features planned for upcoming iterations.

## JSONServer + JWT Auth

This is a mock REST API built with `json-server` and JWT authentication.

### Installation

```bash
npm install
npm run start-auth
```

### Running Tests

```bash
npm test
```

### User Registration

Send a `POST` request to:

```http
POST http://localhost:8000/public/registrar
```

Request body:

```json
{
  "nome": "vinicios neves",
  "email": "vinicios@alura.com.br",
  "senha": "123456",
  "endereco": "Rua Vergueiro, 3185",
  "complemento": "Vila Mariana",
  "cep": "04101-300"
}
```

> **Note:** The `email` field must be unique. Requests with duplicate email addresses will not be persisted.

### User Login

Send a `POST` request to:

```http
POST http://localhost:8000/public/login
```

Request body:

```json
{
  "email": "vinicios@alura.com.br",
  "senha": "123456"
}
```

Successful responses return an access token and user payload:

```json
{
  "access_token": "<ACCESS_TOKEN>",
  "user": { "...user data..." }
}
```

### Authenticating Requests

Include the returned token in the `Authorization` header for protected endpoints:

```http
Authorization: Bearer <ACCESS_TOKEN>
```