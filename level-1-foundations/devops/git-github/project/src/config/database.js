const fs = require('fs')
const path = require('path');
const usuariosPath = path.join(__dirname, '../data/usuarios.json');
const testePath = path.join(__dirname, '../data/test.json');

function readJsonFile(path) {
    const data = fs.readFileSync(path, 'UTF-8');
    return JSON.parse(data.toString());
}

function writeJsonFile(path, data) {
    fs.writeFileSync(path, JSON.stringify(data));
}

let userDB = readJsonFile(usuariosPath)
let testDB = readJsonFile(testePath)

module.exports = { userDB, testDB, readJsonFile, writeJsonFile }