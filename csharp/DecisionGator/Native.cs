// P/Invoke declarations matching code/include/decisiongator.h. Applications use Decisions instead.
using System.Runtime.InteropServices;

namespace DecisionGator;

internal static unsafe class Native
{
    internal const string Library = "decisiongator";

    [StructLayout(LayoutKind.Sequential)]
    internal struct Criteria
    {
        public byte* Yes; public nuint YesBytes;
        public byte* No; public nuint NoBytes;
    }

    [DllImport(Library, EntryPoint = "dg_is_yes_p")]
    internal static extern int IsYesP(byte* content, nuint contentBytes, byte* question, nuint questionBytes, Criteria* criteria, out double pYes);

    [DllImport(Library, EntryPoint = "dg_is_yes_at_threshold")]
    internal static extern int IsYesAtThreshold(byte* content, nuint contentBytes, byte* question, nuint questionBytes, Criteria* criteria, double threshold, out byte yes);

    [DllImport(Library, EntryPoint = "dg_choose_p")]
    internal static extern int ChooseP(byte* content, nuint contentBytes, byte* question, nuint questionBytes, byte** options, nuint* optionBytes, nuint optionCount, Criteria* criteria, int* outIndex, double* outP);

    [DllImport(Library, EntryPoint = "dg_last_error")]
    internal static extern int LastError(byte* buffer, nuint capacity, out nuint required);

    private static readonly object Gate = new();
    private static IntPtr handle;

    static Native()
    {
        NativeLibrary.SetDllImportResolver(typeof(Native).Assembly, (name, _, _) => name == Library ? handle : IntPtr.Zero);
    }

    // Load the library by absolute path from the bundle directory so it can find its model files beside itself
    // (the header asks for this on Unix). Called before every native call; a failure is tried again next time.
    internal static void Load()
    {
        if (Volatile.Read(ref handle) != IntPtr.Zero) return;
        lock (Gate)
        {
            if (handle == IntPtr.Zero) Volatile.Write(ref handle, NativeLibrary.Load(Bundle.Library()));
        }
    }

    internal static string LastErrorMessage()
    {
        LastError(null, 0, out nuint required);
        if (required == 0) return "unknown error";
        var buffer = new byte[(int)required];
        fixed (byte* b = buffer) LastError(b, required, out required);
        return System.Text.Encoding.UTF8.GetString(buffer, 0, Math.Max(0, (int)required - 1));
    }
}
