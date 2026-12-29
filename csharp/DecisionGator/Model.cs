// The package on NuGet holds the native library but not the 578 MB model: it is fetched once, checked against
// its SHA-256 and kept in the cache, the same folder the npm package uses. Same rules as javascript/model.cjs;
// Version, Sha256 and Bytes go with a release, so change them there and here together.
using System.Runtime.InteropServices;
using System.Security.Cryptography;

namespace DecisionGator;

internal static class Model
{
    internal const string Version = "0.5.0";
    private const string Sha256 = "5728973609112df93f0f0cd95a1ae996383b68f8e266da1eceb693c53ca41b4b";
    private const long Bytes = 577946966;

    /// <summary>The name of this platform's folder in the package and the cache, and on the web host; null when there is no build for it.</summary>
    private static (string Folder, string Remote)? Platform => (OperatingSystem.IsWindows(), OperatingSystem.IsMacOS(), OperatingSystem.IsLinux(), RuntimeInformation.ProcessArchitecture) switch
    {
        (true, _, _, Architecture.X64) => ("win32-x64", "windows-x64"),
        (_, true, _, Architecture.Arm64) => ("darwin-arm64", "macos-arm64"),
        (_, _, true, Architecture.X64) => ("linux-x64", "linux-x64"),
        _ => null,
    };

    /// <summary>The native files the NuGet package put beside the application, or null when it did not come from there.</summary>
    internal static string? Packaged()
    {
        if (Platform is not { } platform) return null;
        string folder = Path.Combine(AppContext.BaseDirectory, "decisiongator", platform.Folder);
        return System.IO.Directory.Exists(folder) ? folder : null;
    }

    private static string Cache(string platform)
    {
        string? root = Environment.GetEnvironmentVariable("DECISIONGATOR_CACHE");
        if (string.IsNullOrEmpty(root))
        {
            string home = Environment.GetFolderPath(Environment.SpecialFolder.UserProfile);
            string? xdg = Environment.GetEnvironmentVariable("XDG_CACHE_HOME");
            root = Path.Combine(OperatingSystem.IsWindows() ? Environment.GetFolderPath(Environment.SpecialFolder.LocalApplicationData)
                                : string.IsNullOrEmpty(xdg) ? Path.Combine(home, ".cache") : xdg, "decisiongator");
        }
        return Path.Combine(root, Version, platform);
    }

    /// <summary>A folder with the native library, tokenizer and model together; fetches the model when it is not there yet.</summary>
    internal static async Task<string> ReadyAsync(string packaged, Action<string> say, CancellationToken cancel)
    {
        if (File.Exists(Path.Combine(packaged, "model.onnx"))) return packaged;
        var (folder, remote) = Platform!.Value;
        string cache = Cache(folder);
        System.IO.Directory.CreateDirectory(cache);
        foreach (string from in System.IO.Directory.GetFiles(packaged))
        {
            string to = Path.Combine(cache, Path.GetFileName(from));
            if (Has(to, new FileInfo(from).Length)) continue;
            string part = Part(to);
            File.Copy(from, part, overwrite: true);
            Place(part, to, new FileInfo(from).Length);
        }
        string model = Path.Combine(cache, "model.onnx");
        if (Has(model, Bytes)) return cache;
        if (!string.IsNullOrEmpty(Environment.GetEnvironmentVariable("DECISIONGATOR_NO_DOWNLOAD")))
            throw new DecisionGatorException(2, $"The DecisionGator model is not in {cache}, and DECISIONGATOR_NO_DOWNLOAD is set. Call Bundle.PrepareAsync() once where downloading is allowed.");
        await Download($"https://DecisionGator.com/files/{Version}/{remote}/model.onnx", model, say, cancel).ConfigureAwait(false);
        return cache;
    }

    private static async Task Download(string url, string target, Action<string> say, CancellationToken cancel)
    {
        string part = Part(target);
        say($"DecisionGator: fetching its model once, {Bytes / 1_000_000} MB, to {Path.GetDirectoryName(target)}");
        try
        {
            using var client = new HttpClient { Timeout = Timeout.InfiniteTimeSpan };
            client.DefaultRequestHeaders.UserAgent.ParseAdd($"decisiongator-nuget/{Version}");
            using var response = await client.GetAsync(url, HttpCompletionOption.ResponseHeadersRead, cancel).ConfigureAwait(false);
            response.EnsureSuccessStatusCode();
            using var hash = IncrementalHash.CreateHash(HashAlgorithmName.SHA256);
            long done = 0, told = 0;
            using (var body = await response.Content.ReadAsStreamAsync(cancel).ConfigureAwait(false))
            using (var file = File.Create(part))
            {
                var buffer = new byte[1 << 20];
                int read;
                while ((read = await body.ReadAsync(buffer, cancel).ConfigureAwait(false)) > 0)
                {
                    hash.AppendData(buffer, 0, read);
                    await file.WriteAsync(buffer.AsMemory(0, read), cancel).ConfigureAwait(false);
                    done += read;
                    if (done - told >= Bytes / 10) { told = done; say($"DecisionGator: {done / 1_000_000} of {Bytes / 1_000_000} MB"); }
                }
            }
            if (!Convert.ToHexString(hash.GetHashAndReset()).Equals(Sha256, StringComparison.OrdinalIgnoreCase))
                throw new InvalidDataException($"the {done} bytes received do not match the expected SHA-256");
            Place(part, target, Bytes);
        }
        catch (Exception e) when (e is not OperationCanceledException || !cancel.IsCancellationRequested)
        {
            throw new DecisionGatorException(2, $"Could not fetch the DecisionGator model from {url}: {e.Message}", e);
        }
        finally { File.Delete(part); }
    }

    private static bool Has(string file, long bytes) => File.Exists(file) && new FileInfo(file).Length == bytes;

    private static string Part(string target) => $"{target}.{Environment.ProcessId}.{Guid.NewGuid():N}.part";

    // Another program may have put the same file there, and be using it, in the meantime.
    private static void Place(string part, string target, long bytes)
    {
        try { File.Move(part, target, overwrite: true); }
        catch (Exception e) when (e is IOException or UnauthorizedAccessException && Has(target, bytes)) { File.Delete(part); }
    }
}
