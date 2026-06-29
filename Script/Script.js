const formCadastro = document.getElementById("formCadastro");

if (formCadastro) {

    mostrarUsuarios();

    formCadastro.addEventListener("submit", function (event) {

        event.preventDefault();

        const nome = document.getElementById("nome").value;
        const email = document.getElementById("email-cadastro").value;
        const senha = document.getElementById("senha-cadastro").value;
        const confirmar = document.getElementById("confirmar").value;

        const mensagem = document.getElementById("mensagem");

        if (senha !== confirmar) {
            mensagem.style.color = "red";
            mensagem.textContent = "As senhas não coincidem.";
            return;
        }

        let usuarios = JSON.parse(localStorage.getItem("usuarios")) || [];

        if (usuarios.some(u => u.email === email)) {
            mensagem.style.color = "red";
            mensagem.textContent = "Este e-mail já está cadastrado.";
            return;
        }

        usuarios.push({
            nome,
            email,
            senha
        });

        localStorage.setItem("usuarios", JSON.stringify(usuarios));

        mensagem.style.color = "green";
        mensagem.textContent = "Cadastro realizado com sucesso!";

        formCadastro.reset();

        mostrarUsuarios();

    });

}

function mostrarUsuarios() {

    const lista = document.getElementById("listaUsuarios");

    if (!lista) return;

    lista.innerHTML = "";

    const usuarios = JSON.parse(localStorage.getItem("usuarios")) || [];

    usuarios.forEach(usuario => {

        const li = document.createElement("li");

        li.textContent = `${usuario.nome} - ${usuario.email}`;

        lista.appendChild(li);

    });

}

const formLogin = document.getElementById("formLogin");

if (formLogin) {

    formLogin.addEventListener("submit", function (event) {

        event.preventDefault();

        const email = document.getElementById("email-login").value;
        const senha = document.getElementById("senha-login").value;

        const usuarios = JSON.parse(localStorage.getItem("usuarios")) || [];

        const usuario = usuarios.find(u =>
            u.email === email && u.senha === senha
        );

        const mensagem = document.getElementById("mensagemLogin");

        if (usuario) {

            mensagem.style.color = "green";
            mensagem.textContent = "Login realizado com sucesso!";

        } else {

            mensagem.style.color = "red";
            mensagem.textContent = "E-mail ou senha inválidos.";

        }

    });

}