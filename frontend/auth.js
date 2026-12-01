const NossaRotaAuth = (() => {
  const ACCOUNTS_KEY = "nossa-rota-contas";
  const SESSION_KEY = "nossa-rota-sessao";

  const getAccounts = () => {
    try { return JSON.parse(localStorage.getItem(ACCOUNTS_KEY) || "[]"); }
    catch (_) { return []; }
  };

  const saveAccounts = (accounts) => localStorage.setItem(ACCOUNTS_KEY, JSON.stringify(accounts));

  const randomText = (length) => {
    const bytes = new Uint8Array(length);
    if (window.crypto?.getRandomValues) window.crypto.getRandomValues(bytes);
    else for (let i = 0; i < length; i++) bytes[i] = Math.floor(Math.random() * 256);
    return Array.from(bytes, (byte) => byte.toString(16).padStart(2, "0")).join("");
  };

  const hashPassword = async (password, salt) => {
    if (window.crypto?.subtle) {
      const data = new TextEncoder().encode(salt + password);
      const digest = await crypto.subtle.digest("SHA-256", data);
      return Array.from(new Uint8Array(digest), (byte) => byte.toString(16).padStart(2, "0")).join("");
    }
    let hash = 2166136261;
    for (const char of salt + password) {
      hash ^= char.charCodeAt(0);
      hash = Math.imul(hash, 16777619);
    }
    return (hash >>> 0).toString(16);
  };

  const currentUser = () => {
    const email = sessionStorage.getItem(SESSION_KEY) || localStorage.getItem(SESSION_KEY);
    if (!email) return null;
    return getAccounts().find((account) => account.email === email.toLowerCase()) || null;
  };

  const register = async (account) => {
    const email = account.email.trim().toLowerCase();
    const accounts = getAccounts();
    if (accounts.some((item) => item.email === email)) throw new Error("Este e-mail já possui uma conta.");
    const salt = randomText(16);
    const passwordHash = await hashPassword(account.password, salt);
    const newAccount = {
      nome: account.nome.trim(),
      email,
      empresa: account.empresa.trim(),
      perfil: account.perfil,
      cidade: account.cidade,
      telefone: account.telefone.trim(),
      cnpj: account.cnpj.trim(),
      salt,
      passwordHash,
      createdAt: new Date().toISOString()
    };
    saveAccounts([...accounts, newAccount]);
    await login(email, account.password);
  };

  const login = async (email, password) => {
    const account = getAccounts().find((item) => item.email === email.trim().toLowerCase());
    if (!account) throw new Error("E-mail ou senha incorretos.");
    const passwordHash = await hashPassword(password, account.salt);
    if (passwordHash !== account.passwordHash) throw new Error("E-mail ou senha incorretos.");
    sessionStorage.setItem(SESSION_KEY, account.email);
    localStorage.setItem(SESSION_KEY, account.email);
    return account;
  };

  const logout = () => {
    sessionStorage.removeItem(SESSION_KEY);
    localStorage.removeItem(SESSION_KEY);
  };

  const resetPassword = async (email, newPassword) => {
    const accounts = getAccounts();
    const index = accounts.findIndex((item) => item.email === email.trim().toLowerCase());
    if (index === -1) throw new Error("Não encontramos uma conta com este e-mail.");
    const salt = randomText(16);
    accounts[index].salt = salt;
    accounts[index].passwordHash = await hashPassword(newPassword, salt);
    saveAccounts(accounts);
  };

  const setupPasswordToggles = () => {
    document.querySelectorAll("[data-target]").forEach((button) => {
      button.addEventListener("click", () => {
        const input = document.getElementById(button.dataset.target);
        if (!input) return;
        const show = input.type === "password";
        input.type = show ? "text" : "password";
        button.textContent = show ? "Ocultar" : "Mostrar";
        button.setAttribute("aria-label", show ? "Ocultar senha" : "Mostrar senha");
      });
    });
  };

  return { getAccounts, currentUser, register, login, logout, resetPassword, setupPasswordToggles };
})();

document.querySelectorAll('a[href="cadastro.html"]').forEach((link) => {
  if (link.textContent.trim() === "Minha conta") {
    link.href = NossaRotaAuth.currentUser() ? "conta.html" : "cadastro.html";
  }
});
