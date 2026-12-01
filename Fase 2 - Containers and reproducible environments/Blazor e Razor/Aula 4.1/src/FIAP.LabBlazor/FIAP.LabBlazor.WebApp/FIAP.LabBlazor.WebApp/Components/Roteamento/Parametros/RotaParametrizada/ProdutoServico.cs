public class Produto
{
    public int Id { get; set; }
    public string Nome { get; set; } = string.Empty;
    public decimal Preco { get; set; }
}

public interface IProdutoServico
{
    Task<Produto?> ObterPorIdAsync(int id);
    Task<IReadOnlyList<Produto>> ObterTodosAsync();
}

public class ProdutoServico : IProdutoServico
{
    private readonly IReadOnlyList<Produto> produtos =
        [
            new() { Id = 1, Nome = "Notebook", Preco = 7000 },
            new() { Id = 2, Nome = "Mouse", Preco = 50 },
            new() { Id = 3, Nome = "Monitor", Preco = 700 }
        ];

    public Task<Produto?> ObterPorIdAsync(int id)
    {
        var produto = produtos.SingleOrDefault(u => u.Id == id);
        return Task.FromResult(produto);
    }

    public Task<IReadOnlyList<Produto>> ObterTodosAsync()
    {
        return Task.FromResult(produtos);
    }
}