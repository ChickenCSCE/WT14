Add-Type -TypeDefinition @'
using System;
using System.Text;
using System.Runtime.InteropServices;

public class ConReader {
    [StructLayout(LayoutKind.Sequential)]
    public struct COORD { public short X; public short Y; }
    [StructLayout(LayoutKind.Sequential)]
    public struct SMALL_RECT { public short Left; public short Top; public short Right; public short Bottom; }
    [StructLayout(LayoutKind.Sequential)]
    public struct CONSOLE_SCREEN_BUFFER_INFO {
        public COORD dwSize; public COORD dwCursorPosition; public ushort wAttributes;
        public SMALL_RECT srWindow; public COORD dwMaximumWindowSize;
    }
    [DllImport("kernel32.dll", SetLastError=true)] public static extern bool AttachConsole(uint pid);
    [DllImport("kernel32.dll", SetLastError=true)] public static extern bool FreeConsole();
    [DllImport("kernel32.dll", SetLastError=true, CharSet=CharSet.Unicode)]
    public static extern IntPtr CreateFileW(string name, uint access, uint share, IntPtr sa, uint disp, uint flags, IntPtr tmpl);
    [DllImport("kernel32.dll", SetLastError=true)]
    public static extern bool GetConsoleScreenBufferInfo(IntPtr h, out CONSOLE_SCREEN_BUFFER_INFO info);
    [DllImport("kernel32.dll", SetLastError=true, CharSet=CharSet.Unicode)]
    public static extern bool ReadConsoleOutputCharacterW(IntPtr h, StringBuilder buf, uint len, COORD coord, out uint read);

    public static string Dump(uint pid) {
        var sb = new StringBuilder();
        if (!AttachConsole(pid)) return "AttachConsole failed: " + Marshal.GetLastWin32Error();
        try {
            IntPtr h = CreateFileW("CONOUT$", 0x80000000 | 0x40000000, 3, IntPtr.Zero, 3, 0, IntPtr.Zero);
            if (h == (IntPtr)(-1)) return "CreateFile(CONOUT$) failed: " + Marshal.GetLastWin32Error();
            CONSOLE_SCREEN_BUFFER_INFO info;
            if (!GetConsoleScreenBufferInfo(h, out info)) return "GetConsoleScreenBufferInfo failed";
            sb.AppendLine("buffer " + info.dwSize.X + "x" + info.dwSize.Y + "  window rows " + info.srWindow.Top + ".." + info.srWindow.Bottom);
            int width = info.dwSize.X;
            for (int y = 0; y <= info.srWindow.Bottom; y++) {
                var line = new StringBuilder(width);
                uint read;
                var coord = new COORD { X = 0, Y = (short)y };
                if (!ReadConsoleOutputCharacterW(h, line, (uint)width, coord, out read)) continue;
                string text = line.ToString().TrimEnd();
                if (text.Length > 0) sb.AppendLine(String.Format("{0,3}: {1}", y, text));
            }
        } finally { FreeConsole(); }
        return sb.ToString();
    }
}
'@
"Dump of PID $($args[0]):"
[ConReader]::Dump([uint32]$args[0])
