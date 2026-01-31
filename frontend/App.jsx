function App() {
  async function connectGitHub() {
    const token = prompt("Paste GitHub Token");

    const res = await fetch(
      `http://127.0.0.1:8000/github/user?token=${token}`
    );
    const data = await res.json();

    alert("Connected as " + data.login);
  }

  return (
    <div style={{ padding: "20px" }}>
      <h2>Career Guidance AI</h2>
      <button onClick={connectGitHub}>
        Connect GitHub
      </button>
    </div>
  );
}

export default App;
