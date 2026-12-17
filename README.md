# Laboratório de Segurança Virtualizado

Projeto prático de infraestrutura e segurança da informação, desenvolvido com máquinas virtuais Windows Server e Ubuntu.

## Objetivo

Implementar e demonstrar mecanismos de segurança em um ambiente virtualizado, incluindo autenticação multifator, acesso remoto seguro e proteção de aplicações web.

## Tecnologias utilizadas

- Linux Mint
- Ubuntu 24.04
- Windows Server 2022
- Oracle VirtualBox
- Python
- Flask
- SQLite
- Nginx
- ModSecurity
- OWASP Core Rule Set (CRS)
- Duo MFA
- Remmina (RDP)

## Arquitetura do laboratório

O ambiente utiliza duas máquinas virtuais:

- Windows Server 2022: servidor com acesso remoto RDP protegido por MFA.
- Ubuntu 24.04: servidor da aplicação web Flask, SQLite e ModSecurity.

A comunicação utiliza redes NAT, Host-Only e Rede Interna do VirtualBox.

## Segurança do acesso remoto

O RDP foi configurado na porta TCP 33900, com autenticação em nível de rede (NLA) e integração com Duo MFA.

## Aplicação web

A aplicação foi desenvolvida em Python utilizando Flask e SQLite, com Nginx como proxy reverso.

## Testes de segurança

Foi realizada uma demonstração controlada de SQL Injection em uma rota propositalmente vulnerável.

- Com WAF desativado: a requisição de teste foi aceita.
- Com WAF ativado: a requisição foi bloqueada com HTTP 403.

A aplicação também possui uma rota segura que utiliza consultas SQL parametrizadas.

## ModSecurity e OWASP CRS

O ModSecurity foi configurado como WAF, utilizando o OWASP Core Rule Set para detectar e bloquear requisições suspeitas.

## Evidências

As capturas de tela e os resultados dos testes serão disponibilizados na pasta `evidencias/`.

## Aviso de segurança

Este projeto é exclusivamente educacional. A rota vulnerável `/sqli` deve ser utilizada somente em ambiente isolado de laboratório e nunca deve ser disponibilizada publicamente.
## Documentação

O relatório técnico completo do laboratório está disponível abaixo:

[📄 Visualizar relatório técnico em PDF](docs/Relatorio-Laboratorio-RDP-WAF.pdf)
## Autor

Projeto acadêmico desenvolvido para fins de estudo em infraestrutura e segurança da informação.
