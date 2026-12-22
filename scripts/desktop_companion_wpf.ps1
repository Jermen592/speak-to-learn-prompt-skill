param(
    [string]$CaptureDir = ""
)

$ErrorActionPreference = "Stop"

try {
    [Console]::InputEncoding = New-Object System.Text.UTF8Encoding($false)
    [Console]::OutputEncoding = New-Object System.Text.UTF8Encoding($false)
} catch {
}

Add-Type -AssemblyName PresentationFramework
Add-Type -AssemblyName PresentationCore
Add-Type -AssemblyName WindowsBase
Add-Type -AssemblyName System.Windows.Forms
Add-Type -AssemblyName System.Drawing

if (-not ([System.Management.Automation.PSTypeName]"StlWin32Style").Type) {
    Add-Type -TypeDefinition @"
using System;
using System.Runtime.InteropServices;

public static class StlWin32Style {
    public const int GWL_EXSTYLE = -20;
    public const int WS_EX_TRANSPARENT = 0x00000020;
    public const int WS_EX_LAYERED = 0x00080000;

    [DllImport("user32.dll", SetLastError = true)]
    public static extern int GetWindowLong(IntPtr hWnd, int nIndex);

    [DllImport("user32.dll", SetLastError = true)]
    public static extern int SetWindowLong(IntPtr hWnd, int nIndex, int dwNewLong);

    public static void SetClickThrough(IntPtr hWnd, bool enabled) {
        if (hWnd == IntPtr.Zero) return;
        int exStyle = GetWindowLong(hWnd, GWL_EXSTYLE);
        if (enabled) {
            SetWindowLong(hWnd, GWL_EXSTYLE, exStyle | WS_EX_LAYERED | WS_EX_TRANSPARENT);
        } else {
            SetWindowLong(hWnd, GWL_EXSTYLE, exStyle & ~WS_EX_TRANSPARENT);
        }
    }
}
"@
}

if (-not ([System.Management.Automation.PSTypeName]"StlStdinPump").Type) {
    Add-Type -TypeDefinition @"
using System;
using System.Collections.Concurrent;
using System.IO;
using System.Threading;

public static class StlStdinPump {
    public static readonly ConcurrentQueue<string> Lines = new ConcurrentQueue<string>();
    public static volatile bool Closed = false;
    private static int _started = 0;

    public static void Start() {
        if (Interlocked.Exchange(ref _started, 1) != 0) return;
        Thread t = new Thread(() => {
            try {
                TextReader reader = Console.In;
                string line;
                while ((line = reader.ReadLine()) != null) {
                    Lines.Enqueue(line);
                }
            } catch {
            } finally {
                Closed = true;
            }
        });
        t.IsBackground = true;
        t.Name = "StlStdinPump";
        t.Start();
    }
}
"@
}

function New-ColorBrush([string]$hex) {
    $c = [System.Windows.Media.ColorConverter]::ConvertFromString($hex)
    $b = New-Object System.Windows.Media.SolidColorBrush($c)
    if ($b.CanFreeze) { $b.Freeze() }
    return $b
}

function Convert-FromHexColor([string]$hex) {
    return [System.Windows.Media.ColorConverter]::ConvertFromString($hex)
}

function Emit-Json([hashtable]$obj) {
    $json = $obj | ConvertTo-Json -Compress -Depth 6
    [Console]::Out.WriteLine($json)
    [Console]::Out.Flush()
}

$script:State = $null
$script:IconFont = New-Object System.Windows.Media.FontFamily("Segoe Fluent Icons, Segoe MDL2 Assets")
$script:UiFont = New-Object System.Windows.Media.FontFamily("Segoe UI Variable Text, Microsoft JhengHei UI, Segoe UI")
$script:DisplayFont = New-Object System.Windows.Media.FontFamily("Segoe UI Variable Display, Microsoft JhengHei UI, Segoe UI")
$script:MonoFont = New-Object System.Windows.Media.FontFamily("Cascadia Code, Cascadia Mono, Consolas")

# Segoe Fluent Icons / MDL2 glyphs (pure ASCII codepoint literals)
$script:GlyphPin = [string][char]0xE718
$script:GlyphPause = [string][char]0xE769
$script:GlyphPlay = [string][char]0xE768
$script:GlyphPrev = [string][char]0xE76B
$script:GlyphNext = [string][char]0xE76C
$script:GlyphClose = [string][char]0xE8BB
$script:GlyphCopy = [string][char]0xE8C8
$script:GlyphCheck = [string][char]0xE73E
$script:GlyphBubble = [string][char]0xE8BD
$script:GlyphDice = [string][char]0xE8B1
$script:GlyphTheme = [string][char]0xE790
$script:GlyphGlobe = [string][char]0xE774
$script:GlyphSync = [string][char]0xE895
$script:GlyphWeb = [string][char]0xE8A7
$script:GlyphDown = [string][char]0xE70D
$script:GlyphQuit = [string][char]0xE7E8
$script:GlyphShield = [string][char]0xEA18
$script:GlyphFolder = [string][char]0xE8B7
$script:GlyphImport = [string][char]0xE896
$script:GlyphSpark = [string][char]0xE734
$script:GlyphHeart = [string][char]0xEB52
$script:GlyphLock = [string][char]0xE72E
$script:GlyphEdge = [string][char]0xE761
$script:GlyphQuiz = [string][char]0xE897
$script:GlyphCompass = [string][char]0xE707
$script:GlyphChevronR = [string][char]0xE76C
$script:GlyphChevronD = [string][char]0xE70D
$script:GlyphSettings = [string][char]0xE713
$script:GlyphBook = [string][char]0xE736
$script:GlyphCat = [string][char]0xE735

$script:BubbleMode = "coach"
$script:QuizRevealed = $false
$script:MenuTab = "look"
$script:MenuSpritesExpanded = $false
$script:SuppressMenuDeactivate = $false
$script:SpriteHovered = $false
$script:LastEntryId = ""
$script:LastEurekaSeq = -1
$script:LastPetSeq = -1
$script:LastQuizSeq = -1
$script:LastClipboardSeq = -1
$script:LastSpritePath = ""
$script:CurrentSpriteWinSize = 148.0
$script:EdgePeekActive = $false

$script:App = New-Object System.Windows.Application
$script:App.ShutdownMode = [System.Windows.ShutdownMode]::OnExplicitShutdown

# ---------------- Sprite Window (scalable frameless transparent companion) ----------------
$spriteXaml = @"
<Window xmlns="http://schemas.microsoft.com/winfx/2006/xaml/presentation"
        xmlns:x="http://schemas.microsoft.com/winfx/2006/xaml"
        Title="Speak-to-Learn Sprite"
        Width="148" Height="148"
        WindowStyle="None" AllowsTransparency="True" Background="Transparent"
        ShowInTaskbar="False" Topmost="True" ResizeMode="NoResize">
  <Grid x:Name="SpriteRoot" Background="#01000000" Cursor="Hand">
    <Grid x:Name="BobContainer" HorizontalAlignment="Center" VerticalAlignment="Center" RenderTransformOrigin="0.5,0.72">
      <Grid.RenderTransform>
        <TransformGroup>
          <ScaleTransform x:Name="SpriteScale" ScaleX="1" ScaleY="1"/>
          <RotateTransform x:Name="SpriteRotate" Angle="0"/>
          <TranslateTransform x:Name="BobTransform" Y="0"/>
        </TransformGroup>
      </Grid.RenderTransform>
      <Image x:Name="SpriteImage" Width="116" Height="116" Stretch="Uniform"
             RenderOptions.BitmapScalingMode="HighQuality" HorizontalAlignment="Center" VerticalAlignment="Center">
        <Image.Effect>
          <DropShadowEffect BlurRadius="16" ShadowDepth="4" Direction="270" Opacity="0.34" Color="#000000"/>
        </Image.Effect>
      </Image>
    </Grid>

    <!-- Status Dot -->
    <Border x:Name="StatusDotWrap" Width="16" Height="16" CornerRadius="8"
            HorizontalAlignment="Right" VerticalAlignment="Top" Margin="0,10,10,0"
            Background="#CC0F172A" BorderBrush="#48FFFFFF" BorderThickness="1">
      <Ellipse x:Name="SpriteStatusDot" Width="8" Height="8" Fill="#94A3B8"
               HorizontalAlignment="Center" VerticalAlignment="Center"/>
    </Border>

    <!-- Paused zZ Badge -->
    <Border x:Name="PausedBadge" Visibility="Collapsed" CornerRadius="10"
            HorizontalAlignment="Right" VerticalAlignment="Top" Margin="0,8,6,0"
            Padding="7,2" Background="#E60F172A" BorderBrush="#48FCD34D" BorderThickness="1">
      <TextBlock Text="zZ" FontFamily="Cascadia Code, Consolas" FontSize="11" FontWeight="Bold" Foreground="#FDE68A"/>
    </Border>

    <!-- Click-Through Lock Icon -->
    <Border x:Name="LockBadge" Visibility="Collapsed" CornerRadius="8"
            HorizontalAlignment="Left" VerticalAlignment="Top" Margin="8,8,0,0"
            Padding="4,2" Background="#CC0F172A" BorderBrush="#66F59E0B" BorderThickness="1">
      <TextBlock x:Name="LockBadgeGlyph" FontFamily="Segoe Fluent Icons, Segoe MDL2 Assets" FontSize="10" Foreground="#FCD34D"/>
    </Border>

    <!-- Ambient Hover Progress Pill (8/12) -->
    <Border x:Name="ProgressPill" Visibility="Collapsed" CornerRadius="9"
            HorizontalAlignment="Center" VerticalAlignment="Bottom" Margin="0,0,0,4"
            Padding="7,2" Background="#DD1A2033" BorderBrush="#66F0B44C" BorderThickness="1">
      <TextBlock x:Name="ProgressPillText" FontFamily="Cascadia Code, Consolas" FontSize="10" FontWeight="Bold" Foreground="#F6EFE0"/>
    </Border>

    <!-- Floating Heart / Sparkle Feedback -->
    <TextBlock x:Name="FloatBadge" Opacity="0" Visibility="Collapsed"
               FontFamily="Segoe Fluent Icons, Segoe MDL2 Assets" FontSize="18"
               HorizontalAlignment="Center" VerticalAlignment="Top" Margin="0,12,0,0"
               Foreground="#FB7185" IsHitTestVisible="False">
      <TextBlock.RenderTransform>
        <TranslateTransform x:Name="FloatTransform" Y="0"/>
      </TextBlock.RenderTransform>
    </TextBlock>
  </Grid>
</Window>
"@

$script:SpriteWin = [System.Windows.Markup.XamlReader]::Parse($spriteXaml)
$script:SpriteRoot = $script:SpriteWin.FindName("SpriteRoot")
$script:BobContainer = $script:SpriteWin.FindName("BobContainer")
$script:SpriteScale = $script:SpriteWin.FindName("SpriteScale")
$script:SpriteRotate = $script:SpriteWin.FindName("SpriteRotate")
$script:BobTransform = $script:SpriteWin.FindName("BobTransform")
$script:SpriteImage = $script:SpriteWin.FindName("SpriteImage")
$script:StatusDotWrap = $script:SpriteWin.FindName("StatusDotWrap")
$script:SpriteStatusDot = $script:SpriteWin.FindName("SpriteStatusDot")
$script:PausedBadge = $script:SpriteWin.FindName("PausedBadge")
$script:LockBadge = $script:SpriteWin.FindName("LockBadge")
$script:LockBadgeGlyph = $script:SpriteWin.FindName("LockBadgeGlyph")
$script:LockBadgeGlyph.Text = $script:GlyphLock
$script:ProgressPill = $script:SpriteWin.FindName("ProgressPill")
$script:ProgressPillText = $script:SpriteWin.FindName("ProgressPillText")
$script:FloatBadge = $script:SpriteWin.FindName("FloatBadge")
$script:FloatTransform = $script:SpriteWin.FindName("FloatTransform")

function Start-IdleBobAnimation([bool]$paused) {
    if ($paused) {
        $script:BobTransform.BeginAnimation([System.Windows.Media.TranslateTransform]::YProperty, $null)
        $script:BobTransform.Y = 0
        return
    }
    $bobAnim = New-Object System.Windows.Media.Animation.DoubleAnimation
    $bobAnim.From = 1.8
    $bobAnim.To = -3.8
    $bobAnim.Duration = [System.Windows.Duration]::new([TimeSpan]::FromSeconds(1.85))
    $bobAnim.AutoReverse = $true
    $bobAnim.RepeatBehavior = [System.Windows.Media.Animation.RepeatBehavior]::Forever
    $bobEase = New-Object System.Windows.Media.Animation.SineEase
    $bobEase.EasingMode = [System.Windows.Media.Animation.EasingMode]::EaseInOut
    $bobAnim.EasingFunction = $bobEase
    $script:BobTransform.BeginAnimation([System.Windows.Media.TranslateTransform]::YProperty, $bobAnim)
}

function Play-CelebrationHop([bool]$showHeart) {
    # Squash-and-stretch celebration hop on ScaleTransform + TranslateTransform
    $sx = New-Object System.Windows.Media.Animation.DoubleAnimationUsingKeyFrames
    $sx.Duration = [System.Windows.Duration]::new([TimeSpan]::FromMilliseconds(460))
    [void]$sx.KeyFrames.Add((New-Object System.Windows.Media.Animation.LinearDoubleKeyFrame(1.12, [System.Windows.Media.Animation.KeyTime]::FromPercent(0.20))))
    [void]$sx.KeyFrames.Add((New-Object System.Windows.Media.Animation.LinearDoubleKeyFrame(0.92, [System.Windows.Media.Animation.KeyTime]::FromPercent(0.45))))
    [void]$sx.KeyFrames.Add((New-Object System.Windows.Media.Animation.LinearDoubleKeyFrame(1.06, [System.Windows.Media.Animation.KeyTime]::FromPercent(0.72))))
    [void]$sx.KeyFrames.Add((New-Object System.Windows.Media.Animation.LinearDoubleKeyFrame(1.0, [System.Windows.Media.Animation.KeyTime]::FromPercent(1.0))))
    $sy = New-Object System.Windows.Media.Animation.DoubleAnimationUsingKeyFrames
    $sy.Duration = [System.Windows.Duration]::new([TimeSpan]::FromMilliseconds(460))
    [void]$sy.KeyFrames.Add((New-Object System.Windows.Media.Animation.LinearDoubleKeyFrame(0.88, [System.Windows.Media.Animation.KeyTime]::FromPercent(0.20))))
    [void]$sy.KeyFrames.Add((New-Object System.Windows.Media.Animation.LinearDoubleKeyFrame(1.14, [System.Windows.Media.Animation.KeyTime]::FromPercent(0.45))))
    [void]$sy.KeyFrames.Add((New-Object System.Windows.Media.Animation.LinearDoubleKeyFrame(0.96, [System.Windows.Media.Animation.KeyTime]::FromPercent(0.72))))
    [void]$sy.KeyFrames.Add((New-Object System.Windows.Media.Animation.LinearDoubleKeyFrame(1.0, [System.Windows.Media.Animation.KeyTime]::FromPercent(1.0))))
    $script:SpriteScale.BeginAnimation([System.Windows.Media.ScaleTransform]::ScaleXProperty, $sx)
    $script:SpriteScale.BeginAnimation([System.Windows.Media.ScaleTransform]::ScaleYProperty, $sy)

    # Floating heart or sparkle badge
    $script:FloatBadge.Text = if ($showHeart) { $script:GlyphHeart } else { $script:GlyphSpark }
    $script:FloatBadge.Foreground = if ($showHeart) { (New-ColorBrush "#FB7185") } else { (New-ColorBrush "#F59E0B") }
    $script:FloatBadge.Visibility = [System.Windows.Visibility]::Visible
    $fy = New-Object System.Windows.Media.Animation.DoubleAnimation(8.0, -24.0, [System.Windows.Duration]::new([TimeSpan]::FromMilliseconds(720)))
    $fo = New-Object System.Windows.Media.Animation.DoubleAnimationUsingKeyFrames
    $fo.Duration = [System.Windows.Duration]::new([TimeSpan]::FromMilliseconds(720))
    [void]$fo.KeyFrames.Add((New-Object System.Windows.Media.Animation.LinearDoubleKeyFrame(1.0, [System.Windows.Media.Animation.KeyTime]::FromPercent(0.18))))
    [void]$fo.KeyFrames.Add((New-Object System.Windows.Media.Animation.LinearDoubleKeyFrame(1.0, [System.Windows.Media.Animation.KeyTime]::FromPercent(0.68))))
    [void]$fo.KeyFrames.Add((New-Object System.Windows.Media.Animation.LinearDoubleKeyFrame(0.0, [System.Windows.Media.Animation.KeyTime]::FromPercent(1.0))))
    $script:FloatTransform.BeginAnimation([System.Windows.Media.TranslateTransform]::YProperty, $fy)
    $script:FloatBadge.BeginAnimation([System.Windows.UIElement]::OpacityProperty, $fo)
}

Start-IdleBobAnimation $false

# ---------------- Compact Storybook Bubble HUD Window ----------------
$bubbleXaml = @"
<Window xmlns="http://schemas.microsoft.com/winfx/2006/xaml/presentation"
        xmlns:x="http://schemas.microsoft.com/winfx/2006/xaml"
        Title="Speak-to-Learn Coach"
        Width="444" SizeToContent="Height"
        WindowStyle="None" AllowsTransparency="True" Background="Transparent"
        ShowInTaskbar="False" Topmost="True" ResizeMode="NoResize">
  <Grid x:Name="BubbleRoot" Background="Transparent">
    <Border x:Name="BubbleCard" Margin="18" CornerRadius="18" BorderThickness="1.5" Padding="16,14,16,13" SnapsToDevicePixels="True">
      <Border.Effect>
        <DropShadowEffect x:Name="BubbleShadow" BlurRadius="26" ShadowDepth="8" Direction="270" Opacity="0.44" Color="#000000"/>
      </Border.Effect>
      <StackPanel>
        <!-- Grouped Header Row: Title + < 01/12 > + Pin / Pause / Close -->
        <Grid Margin="0,0,0,9">
          <Grid.ColumnDefinitions>
            <ColumnDefinition Width="*"/>
            <ColumnDefinition Width="Auto"/>
          </Grid.ColumnDefinitions>
          <StackPanel Orientation="Horizontal" VerticalAlignment="Center" Grid.Column="0">
            <TextBlock x:Name="HeaderIcon" FontFamily="Segoe Fluent Icons, Segoe MDL2 Assets" FontSize="12"
                       VerticalAlignment="Center" Margin="0,0,5,0"/>
            <TextBlock x:Name="HeaderText" FontSize="11.5" FontWeight="SemiBold" VerticalAlignment="Center"/>
            <Border x:Name="CounterGroup" CornerRadius="9" BorderThickness="1" Padding="2,1" Margin="8,0,0,0" VerticalAlignment="Center">
              <StackPanel Orientation="Horizontal">
                <Button x:Name="BtnPrev" Width="19" Height="19" BorderThickness="0" Cursor="Hand" Focusable="False"/>
                <TextBlock x:Name="CounterText" FontFamily="Cascadia Code, Consolas" FontSize="10.5" FontWeight="SemiBold"
                           VerticalAlignment="Center" Margin="4,0,4,0"/>
                <Button x:Name="BtnNext" Width="19" Height="19" BorderThickness="0" Cursor="Hand" Focusable="False"/>
              </StackPanel>
            </Border>
            <Border x:Name="GoldBadge" Visibility="Collapsed" CornerRadius="8" BorderThickness="1" Padding="5,1" Margin="6,0,0,0" VerticalAlignment="Center" Background="#F6D77A" BorderBrush="#B7860B">
              <StackPanel Orientation="Horizontal">
                <TextBlock x:Name="GoldBadgeGlyph" FontFamily="Segoe Fluent Icons, Segoe MDL2 Assets" FontSize="9.5" Foreground="#7A5200" VerticalAlignment="Center" Margin="0,0,3,0"/>
                <TextBlock x:Name="GoldBadgeText" FontFamily="Cascadia Code, Consolas" FontSize="9" FontWeight="Bold" Foreground="#5C3B00" VerticalAlignment="Center"/>
              </StackPanel>
            </Border>
          </StackPanel>
          <StackPanel Orientation="Horizontal" VerticalAlignment="Center" Grid.Column="1">
            <Button x:Name="BtnPin" Width="24" Height="24" Margin="2,0,0,0" BorderThickness="0" Cursor="Hand" Focusable="False"/>
            <Button x:Name="BtnPause" Width="24" Height="24" Margin="3,0,0,0" BorderThickness="0" Cursor="Hand" Focusable="False"/>
            <Button x:Name="BtnClose" Width="24" Height="24" Margin="3,0,0,0" BorderThickness="0" Cursor="Hand" Focusable="False"/>
          </StackPanel>
        </Grid>

        <!-- 3 Instant Mode Switcher Pills: Coach | 5s Quiz | Compass -->
        <Grid x:Name="ModeBar" Margin="0,0,0,11">
          <Grid.ColumnDefinitions>
            <ColumnDefinition Width="*"/>
            <ColumnDefinition Width="*"/>
            <ColumnDefinition Width="*"/>
          </Grid.ColumnDefinitions>
          <Button x:Name="TabModeCoach" Grid.Column="0" Height="26" Margin="0,0,3,0" BorderThickness="1" Cursor="Hand" Focusable="False"/>
          <Button x:Name="TabModeQuiz" Grid.Column="1" Height="26" Margin="2,0,2,0" BorderThickness="1" Cursor="Hand" Focusable="False"/>
          <Button x:Name="TabModeCompass" Grid.Column="2" Height="26" Margin="3,0,0,0" BorderThickness="1" Cursor="Hand" Focusable="False"/>
        </Grid>

        <!-- Empty State Panel -->
        <StackPanel x:Name="EmptyPanel" Visibility="Collapsed">
          <TextBlock x:Name="EmptyTitle" FontSize="16.5" FontWeight="Bold" TextWrapping="Wrap" Margin="0,2,0,6"/>
          <TextBlock x:Name="EmptyBody" FontSize="12.5" TextWrapping="Wrap" LineHeight="19" Margin="0,0,0,12"/>
          <WrapPanel Orientation="Horizontal" Margin="0,0,0,6">
            <Button x:Name="BtnSyncAllEmpty" Height="30" Padding="13,0" Margin="0,0,8,0" BorderThickness="1" Cursor="Hand" Focusable="False"/>
            <Button x:Name="BtnWebEmpty" Height="30" Padding="13,0" BorderThickness="1" Cursor="Hand" Focusable="False"/>
          </WrapPanel>
        </StackPanel>

        <!-- Mode 1: Coach Content Panel -->
        <StackPanel x:Name="EntryPanel">
          <TextBlock x:Name="EntryTitle" FontSize="17" FontWeight="Bold" TextWrapping="Wrap" LineHeight="23" Margin="0,0,0,8"/>

          <Border x:Name="SpokenBox" CornerRadius="10" BorderThickness="1" Padding="11,7" Margin="0,0,0,9">
            <StackPanel>
              <TextBlock x:Name="SpokenText" FontSize="12" TextWrapping="Wrap" LineHeight="18" Cursor="Hand"/>
              <TextBlock x:Name="ToggleOrigText" FontSize="10.5" FontWeight="SemiBold" Margin="0,3,0,0"
                         HorizontalAlignment="Right" Cursor="Hand" Visibility="Collapsed"/>
            </StackPanel>
          </Border>

          <TextBlock x:Name="UpgradeLabel" FontSize="11" FontWeight="SemiBold" Margin="0,0,0,4"/>
          <Border x:Name="CodeBox" CornerRadius="11" BorderThickness="1" Padding="11,9" Margin="0,0,0,11">
            <TextBlock x:Name="PromptCodeText" FontFamily="Cascadia Code, Cascadia Mono, Consolas" FontSize="12"
                       TextWrapping="Wrap" LineHeight="18.5"/>
          </Border>

          <!-- Pill Action Buttons: Copy | Master | Obsidian | Web -->
          <Grid Margin="0,0,0,3">
            <Grid.ColumnDefinitions>
              <ColumnDefinition Width="Auto"/>
              <ColumnDefinition Width="Auto"/>
              <ColumnDefinition Width="Auto"/>
              <ColumnDefinition Width="*"/>
              <ColumnDefinition Width="Auto"/>
            </Grid.ColumnDefinitions>
            <Button x:Name="BtnCopy" Grid.Column="0" Height="30" Padding="9,0" Margin="0,0,4,0" BorderThickness="1" Cursor="Hand" Focusable="False"/>
            <Button x:Name="BtnMaster" Grid.Column="1" Height="30" Padding="8,0" Margin="0,0,4,0" BorderThickness="1" Cursor="Hand" Focusable="False"/>
            <Button x:Name="BtnObsidian" Grid.Column="2" Height="30" Padding="8,0" Margin="0,0,4,0" BorderThickness="1" Cursor="Hand" Focusable="False"/>
            <Button x:Name="BtnWeb" Grid.Column="4" Height="30" Padding="8,0" BorderThickness="1" Cursor="Hand" Focusable="False"/>
          </Grid>
        </StackPanel>

        <!-- Mode 2: 5s Recall Quiz Panel -->
        <StackPanel x:Name="QuizPanel" Visibility="Collapsed">
          <TextBlock x:Name="QuizQuestionText" FontSize="13.5" FontWeight="Bold" TextWrapping="Wrap" Margin="0,0,0,8"/>
          <Border x:Name="QuizCueBox" CornerRadius="10" BorderThickness="1" Padding="11,8" Margin="0,0,0,10">
            <TextBlock x:Name="QuizCueText" FontSize="12.5" TextWrapping="Wrap" LineHeight="18.5"/>
          </Border>
          <Border x:Name="QuizHiddenBox" CornerRadius="11" BorderThickness="1" Padding="12,14" Margin="0,0,0,10">
            <StackPanel HorizontalAlignment="Center">
              <TextBlock x:Name="QuizHiddenHint" FontSize="11.5" TextAlignment="Center" TextWrapping="Wrap" Margin="0,0,0,8"/>
              <Button x:Name="BtnQuizReveal" Height="30" Padding="16,0" BorderThickness="1" Cursor="Hand" Focusable="False"/>
            </StackPanel>
          </Border>
          <StackPanel x:Name="QuizAnswerPanel" Visibility="Collapsed">
            <TextBlock x:Name="QuizAnswerTitle" FontSize="15.5" FontWeight="Bold" TextWrapping="Wrap" Margin="0,0,0,6"/>
            <Border x:Name="QuizAnswerBox" CornerRadius="10" BorderThickness="1" Padding="11,9" Margin="0,0,0,10">
              <TextBlock x:Name="QuizAnswerCode" FontFamily="Cascadia Code, Cascadia Mono, Consolas" FontSize="12" TextWrapping="Wrap" LineHeight="18"/>
            </Border>
            <Grid>
              <Grid.ColumnDefinitions>
                <ColumnDefinition Width="*"/>
                <ColumnDefinition Width="*"/>
                <ColumnDefinition Width="*"/>
              </Grid.ColumnDefinitions>
              <Button x:Name="BtnQuizAgain" Grid.Column="0" Height="30" Margin="0,0,3,0" Padding="6,0" BorderThickness="1" Cursor="Hand" Focusable="False"/>
              <Button x:Name="BtnQuizGood" Grid.Column="1" Height="30" Margin="3,0,3,0" Padding="6,0" BorderThickness="1" Cursor="Hand" Focusable="False"/>
              <Button x:Name="BtnQuizEasy" Grid.Column="2" Height="30" Margin="3,0,0,0" Padding="6,0" BorderThickness="1" Cursor="Hand" Focusable="False"/>
            </Grid>
          </StackPanel>
        </StackPanel>

        <!-- Mode 3: Quick Term Compass Panel -->
        <StackPanel x:Name="CompassPanel" Visibility="Collapsed">
          <TextBlock x:Name="CompassTitle" FontSize="14.5" FontWeight="Bold" Margin="0,0,0,3"/>
          <TextBlock x:Name="CompassHint" FontSize="11.5" TextWrapping="Wrap" Margin="0,0,0,9"/>
          <UniformGrid x:Name="CompassGrid" Columns="2" Margin="0,0,0,4"/>
        </StackPanel>

        <!-- Ephemeral Status Toast -->
        <TextBlock x:Name="StatusBanner" FontSize="11.5" FontWeight="SemiBold" Margin="0,6,0,0" Visibility="Collapsed"/>

        <!-- Compact Single-Row Footer: Agent Dot + Name + Progress Bar + Shield Tooltip -->
        <Border x:Name="AgentBar" CornerRadius="9" BorderThickness="1" Padding="8,5" Margin="0,9,0,0">
          <Grid>
            <Grid.ColumnDefinitions>
              <ColumnDefinition Width="Auto"/>
              <ColumnDefinition Width="*"/>
              <ColumnDefinition Width="Auto"/>
              <ColumnDefinition Width="Auto"/>
              <ColumnDefinition Width="Auto"/>
            </Grid.ColumnDefinitions>
            <Ellipse x:Name="AgentBarDot" Grid.Column="0" Width="7" Height="7" VerticalAlignment="Center" Margin="0,0,6,0"/>
            <TextBlock x:Name="AgentBarText" Grid.Column="1" FontSize="11" FontWeight="SemiBold"
                       VerticalAlignment="Center" TextTrimming="CharacterEllipsis"/>
            <StackPanel Grid.Column="2" Orientation="Horizontal" VerticalAlignment="Center" Margin="6,0,6,0">
              <Border x:Name="ProgTrack" Width="46" Height="5" CornerRadius="2.5" VerticalAlignment="Center" ClipToBounds="True">
                <Border x:Name="ProgFill" HorizontalAlignment="Left" Width="0" Height="5" CornerRadius="2.5"/>
              </Border>
              <TextBlock x:Name="ProgLabel" FontFamily="Cascadia Code, Consolas" FontSize="10" FontWeight="SemiBold"
                         VerticalAlignment="Center" Margin="5,0,0,0"/>
            </StackPanel>
            <TextBlock x:Name="TimerText" Grid.Column="3" FontFamily="Cascadia Code, Consolas" FontSize="10"
                       VerticalAlignment="Center" Margin="0,0,6,0"/>
            <Border x:Name="ShieldChip" Grid.Column="4" CornerRadius="6" Padding="3,1" Cursor="Help" Background="Transparent">
              <TextBlock x:Name="PrivacyIcon" FontFamily="Segoe Fluent Icons, Segoe MDL2 Assets" FontSize="11" VerticalAlignment="Center"/>
            </Border>
          </Grid>
        </Border>
      </StackPanel>
    </Border>
  </Grid>
</Window>
"@

$script:BubbleWin = [System.Windows.Markup.XamlReader]::Parse($bubbleXaml)
$script:BubbleRoot = $script:BubbleWin.FindName("BubbleRoot")
$script:BubbleCard = $script:BubbleWin.FindName("BubbleCard")
$script:BubbleShadow = $script:BubbleWin.FindName("BubbleShadow")
$script:HeaderIcon = $script:BubbleWin.FindName("HeaderIcon")
$script:HeaderText = $script:BubbleWin.FindName("HeaderText")
$script:CounterGroup = $script:BubbleWin.FindName("CounterGroup")
$script:CounterText = $script:BubbleWin.FindName("CounterText")
$script:BtnPrev = $script:BubbleWin.FindName("BtnPrev")
$script:BtnNext = $script:BubbleWin.FindName("BtnNext")
$script:BtnPin = $script:BubbleWin.FindName("BtnPin")
$script:BtnPause = $script:BubbleWin.FindName("BtnPause")
$script:BtnClose = $script:BubbleWin.FindName("BtnClose")
$script:TabModeCoach = $script:BubbleWin.FindName("TabModeCoach")
$script:TabModeQuiz = $script:BubbleWin.FindName("TabModeQuiz")
$script:TabModeCompass = $script:BubbleWin.FindName("TabModeCompass")
$script:EmptyPanel = $script:BubbleWin.FindName("EmptyPanel")
$script:EmptyTitle = $script:BubbleWin.FindName("EmptyTitle")
$script:EmptyBody = $script:BubbleWin.FindName("EmptyBody")
$script:BtnSyncAllEmpty = $script:BubbleWin.FindName("BtnSyncAllEmpty")
$script:BtnWebEmpty = $script:BubbleWin.FindName("BtnWebEmpty")
$script:EntryPanel = $script:BubbleWin.FindName("EntryPanel")
$script:EntryTitle = $script:BubbleWin.FindName("EntryTitle")
$script:SpokenBox = $script:BubbleWin.FindName("SpokenBox")
$script:SpokenText = $script:BubbleWin.FindName("SpokenText")
$script:ToggleOrigText = $script:BubbleWin.FindName("ToggleOrigText")
$script:UpgradeLabel = $script:BubbleWin.FindName("UpgradeLabel")
$script:CodeBox = $script:BubbleWin.FindName("CodeBox")
$script:PromptCodeText = $script:BubbleWin.FindName("PromptCodeText")
$script:BtnCopy = $script:BubbleWin.FindName("BtnCopy")
$script:BtnMaster = $script:BubbleWin.FindName("BtnMaster")
$script:BtnObsidian = $script:BubbleWin.FindName("BtnObsidian")
$script:BtnWeb = $script:BubbleWin.FindName("BtnWeb")
$script:QuizPanel = $script:BubbleWin.FindName("QuizPanel")
$script:QuizQuestionText = $script:BubbleWin.FindName("QuizQuestionText")
$script:QuizCueBox = $script:BubbleWin.FindName("QuizCueBox")
$script:QuizCueText = $script:BubbleWin.FindName("QuizCueText")
$script:QuizHiddenBox = $script:BubbleWin.FindName("QuizHiddenBox")
$script:QuizHiddenHint = $script:BubbleWin.FindName("QuizHiddenHint")
$script:BtnQuizReveal = $script:BubbleWin.FindName("BtnQuizReveal")
$script:QuizAnswerPanel = $script:BubbleWin.FindName("QuizAnswerPanel")
$script:QuizAnswerTitle = $script:BubbleWin.FindName("QuizAnswerTitle")
$script:QuizAnswerBox = $script:BubbleWin.FindName("QuizAnswerBox")
$script:QuizAnswerCode = $script:BubbleWin.FindName("QuizAnswerCode")
$script:BtnQuizAgain = $script:BubbleWin.FindName("BtnQuizAgain")
$script:BtnQuizGood = $script:BubbleWin.FindName("BtnQuizGood")
$script:BtnQuizEasy = $script:BubbleWin.FindName("BtnQuizEasy")
$script:GoldBadge = $script:BubbleWin.FindName("GoldBadge")
$script:GoldBadgeGlyph = $script:BubbleWin.FindName("GoldBadgeGlyph")
$script:GoldBadgeText = $script:BubbleWin.FindName("GoldBadgeText")
$script:GoldBadgeGlyph.Text = $script:GlyphSpark
$script:CompassPanel = $script:BubbleWin.FindName("CompassPanel")
$script:CompassTitle = $script:BubbleWin.FindName("CompassTitle")
$script:CompassHint = $script:BubbleWin.FindName("CompassHint")
$script:CompassGrid = $script:BubbleWin.FindName("CompassGrid")
$script:StatusBanner = $script:BubbleWin.FindName("StatusBanner")
$script:AgentBar = $script:BubbleWin.FindName("AgentBar")
$script:AgentBarDot = $script:BubbleWin.FindName("AgentBarDot")
$script:AgentBarText = $script:BubbleWin.FindName("AgentBarText")
$script:ProgTrack = $script:BubbleWin.FindName("ProgTrack")
$script:ProgFill = $script:BubbleWin.FindName("ProgFill")
$script:ProgLabel = $script:BubbleWin.FindName("ProgLabel")
$script:TimerText = $script:BubbleWin.FindName("TimerText")
$script:ShieldChip = $script:BubbleWin.FindName("ShieldChip")
$script:PrivacyIcon = $script:BubbleWin.FindName("PrivacyIcon")

# ---------------- 3-Tab KuroCat Right-Click Popover Menu Window ----------------
$menuXaml = @"
<Window xmlns="http://schemas.microsoft.com/winfx/2006/xaml/presentation"
        xmlns:x="http://schemas.microsoft.com/winfx/2006/xaml"
        Title="Speak-to-Learn Menu"
        Width="316" SizeToContent="Height"
        WindowStyle="None" AllowsTransparency="True" Background="Transparent"
        ShowInTaskbar="False" Topmost="True" ResizeMode="NoResize">
  <Grid x:Name="MenuRoot" Background="Transparent">
    <Border x:Name="MenuCard" Margin="14" CornerRadius="16" BorderThickness="1.3" Padding="9" SnapsToDevicePixels="True">
      <Border.Effect>
        <DropShadowEffect x:Name="MenuShadow" BlurRadius="24" ShadowDepth="7" Direction="270" Opacity="0.46" Color="#000000"/>
      </Border.Effect>
      <StackPanel x:Name="MenuItemsPanel"/>
    </Border>
  </Grid>
</Window>
"@

$script:MenuWin = [System.Windows.Markup.XamlReader]::Parse($menuXaml)
$script:MenuRoot = $script:MenuWin.FindName("MenuRoot")
$script:MenuCard = $script:MenuWin.FindName("MenuCard")
$script:MenuShadow = $script:MenuWin.FindName("MenuShadow")
$script:MenuItemsPanel = $script:MenuWin.FindName("MenuItemsPanel")

# Apply crisp Segoe / Cascadia font families cleanly in code
$script:HeaderText.FontFamily = $script:UiFont
$script:EmptyTitle.FontFamily = $script:DisplayFont
$script:EmptyBody.FontFamily = $script:UiFont
$script:EntryTitle.FontFamily = $script:DisplayFont
$script:SpokenText.FontFamily = $script:UiFont
$script:ToggleOrigText.FontFamily = $script:UiFont
$script:UpgradeLabel.FontFamily = $script:UiFont
$script:QuizQuestionText.FontFamily = $script:DisplayFont
$script:QuizCueText.FontFamily = $script:UiFont
$script:QuizHiddenHint.FontFamily = $script:UiFont
$script:QuizAnswerTitle.FontFamily = $script:DisplayFont
$script:CompassTitle.FontFamily = $script:DisplayFont
$script:CompassHint.FontFamily = $script:UiFont
$script:StatusBanner.FontFamily = $script:UiFont
$script:AgentBarText.FontFamily = $script:UiFont

function Get-ThemeTokens([string]$themeId) {
    if ($themeId -eq "storybook-day") {
        return @{
            Id = "storybook-day"
            CardBg = (New-ColorBrush "#FCF6E8")
            CardBorder = (New-ColorBrush "#8F6A3E")
            ShadowColor = (Convert-FromHexColor "#3E2B18")
            ShadowOpacity = 0.24
            HeaderFg = (New-ColorBrush "#8A4B08")
            WinHeaderFg = (New-ColorBrush "#9A4A11")
            PillBg = (New-ColorBrush "#EFE2C6")
            PillFg = (New-ColorBrush "#4A3520")
            PillHover = (New-ColorBrush "#E3D1AB")
            Ink = (New-ColorBrush "#2A1E14")
            Muted = (New-ColorBrush "#6B533B")
            SpokenBg = (New-ColorBrush "#F3E8D0")
            SpokenBorder = (New-ColorBrush "#D3BD94")
            SpokenFg = (New-ColorBrush "#3D2B1B")
            CodeBg = (New-ColorBrush "#EFE2C5")
            CodeBorder = (New-ColorBrush "#CCB489")
            CodeFg = (New-ColorBrush "#24180F")
            PrimaryBg = (New-ColorBrush "#9A4A11")
            PrimaryBorder = (New-ColorBrush "#7F3B0B")
            PrimaryFg = (New-ColorBrush "#FFFBF2")
            PrimaryHover = (New-ColorBrush "#7F3B0B")
            SecBg = (New-ColorBrush "#F5EBDA")
            SecBorder = (New-ColorBrush "#C9B186")
            SecFg = (New-ColorBrush "#2A1E14")
            SecHover = (New-ColorBrush "#E8D7B7")
            Accent = (New-ColorBrush "#B45309")
            OkFg = (New-ColorBrush "#166534")
            WarnFg = (New-ColorBrush "#B45309")
            ErrFg = (New-ColorBrush "#991B1B")
            MenuBg = (New-ColorBrush "#FDF8EC")
            MenuBorder = (New-ColorBrush "#8F6A3E")
            MenuHover = (New-ColorBrush "#EFE2C6")
            MenuSep = (New-ColorBrush "#DCCBA8")
            ActiveChipBg = (New-ColorBrush "#9A4A11")
            ActiveChipFg = (New-ColorBrush "#FFFBF2")
        }
    }

    if ($themeId -eq "storybook-night") {
        return @{
            Id = "storybook-night"
            CardBg = (New-ColorBrush "#F41A2033")
            CardBorder = (New-ColorBrush "#C49A4E")
            ShadowColor = (Convert-FromHexColor "#05070D")
            ShadowOpacity = 0.58
            HeaderFg = (New-ColorBrush "#F6C86E")
            WinHeaderFg = (New-ColorBrush "#FCD34D")
            PillBg = (New-ColorBrush "#28314D")
            PillFg = (New-ColorBrush "#E8DFCB")
            PillHover = (New-ColorBrush "#364266")
            Ink = (New-ColorBrush "#F6EFE0")
            Muted = (New-ColorBrush "#B6AC98")
            SpokenBg = (New-ColorBrush "#222A44")
            SpokenBorder = (New-ColorBrush "#414869")
            SpokenFg = (New-ColorBrush "#EAE1CC")
            CodeBg = (New-ColorBrush "#121626")
            CodeBorder = (New-ColorBrush "#3D4663")
            CodeFg = (New-ColorBrush "#F9F1DF")
            PrimaryBg = (New-ColorBrush "#E8A93E")
            PrimaryBorder = (New-ColorBrush "#F3C167")
            PrimaryFg = (New-ColorBrush "#1A140B")
            PrimaryHover = (New-ColorBrush "#F4BC59")
            SecBg = (New-ColorBrush "#28314D")
            SecBorder = (New-ColorBrush "#475175")
            SecFg = (New-ColorBrush "#F6EFE0")
            SecHover = (New-ColorBrush "#364266")
            Accent = (New-ColorBrush "#F0B44C")
            OkFg = (New-ColorBrush "#6EE7B7")
            WarnFg = (New-ColorBrush "#FCD34D")
            ErrFg = (New-ColorBrush "#FCA5A5")
            MenuBg = (New-ColorBrush "#F6191F31")
            MenuBorder = (New-ColorBrush "#B88E46")
            MenuHover = (New-ColorBrush "#2C3654")
            MenuSep = (New-ColorBrush "#333C59")
            ActiveChipBg = (New-ColorBrush "#E8A93E")
            ActiveChipFg = (New-ColorBrush "#1A140B")
        }
    }

    if ($themeId -eq "swiss") {
        return @{
            Id = "swiss"
            CardBg = (New-ColorBrush "#FFFFFFFF")
            CardBorder = (New-ColorBrush "#FFD8DCE3")
            ShadowColor = (Convert-FromHexColor "#09090B")
            ShadowOpacity = 0.14
            HeaderFg = (New-ColorBrush "#0052FF")
            WinHeaderFg = (New-ColorBrush "#0052FF")
            PillBg = (New-ColorBrush "#FFF1F4F8")
            PillFg = (New-ColorBrush "#475569")
            PillHover = (New-ColorBrush "#FFE4E9F2")
            Ink = (New-ColorBrush "#09090B")
            Muted = (New-ColorBrush "#525866")
            SpokenBg = (New-ColorBrush "#FFF8FAFC")
            SpokenBorder = (New-ColorBrush "#FFE2E5EB")
            SpokenFg = (New-ColorBrush "#334155")
            CodeBg = (New-ColorBrush "#FFF3F5F8")
            CodeBorder = (New-ColorBrush "#FFE2E5EB")
            CodeFg = (New-ColorBrush "#09090B")
            PrimaryBg = (New-ColorBrush "#0052FF")
            PrimaryBorder = (New-ColorBrush "#0052FF")
            PrimaryFg = (New-ColorBrush "#FFFFFFFF")
            PrimaryHover = (New-ColorBrush "#0041CC")
            SecBg = (New-ColorBrush "#FFFFFFFF")
            SecBorder = (New-ColorBrush "#FFD8DCE3")
            SecFg = (New-ColorBrush "#09090B")
            SecHover = (New-ColorBrush "#FFF1F3F6")
            Accent = (New-ColorBrush "#0052FF")
            OkFg = (New-ColorBrush "#047857")
            WarnFg = (New-ColorBrush "#B45309")
            ErrFg = (New-ColorBrush "#B91C1C")
            MenuBg = (New-ColorBrush "#FFFFFFFF")
            MenuBorder = (New-ColorBrush "#FFE2E5EB")
            MenuHover = (New-ColorBrush "#FFF1F4F8")
            MenuSep = (New-ColorBrush "#FFEAECEF")
            ActiveChipBg = (New-ColorBrush "#FF0052FF")
            ActiveChipFg = (New-ColorBrush "#FFFFFFFF")
        }
    }

    # Spatial Liquid Glass (Dark)
    $cardBrush = New-Object System.Windows.Media.LinearGradientBrush
    $cardBrush.StartPoint = [System.Windows.Point]::new(0, 0)
    $cardBrush.EndPoint = [System.Windows.Point]::new(1, 1)
    $cardBrush.GradientStops.Add((New-Object System.Windows.Media.GradientStop((Convert-FromHexColor "#F0142233"), 0.0)))
    $cardBrush.GradientStops.Add((New-Object System.Windows.Media.GradientStop((Convert-FromHexColor "#EB0D1522"), 0.48)))
    $cardBrush.GradientStops.Add((New-Object System.Windows.Media.GradientStop((Convert-FromHexColor "#EE0A111D"), 1.0)))
    if ($cardBrush.CanFreeze) { $cardBrush.Freeze() }

    $rimBrush = New-Object System.Windows.Media.LinearGradientBrush
    $rimBrush.StartPoint = [System.Windows.Point]::new(0, 0)
    $rimBrush.EndPoint = [System.Windows.Point]::new(1, 1)
    $rimBrush.GradientStops.Add((New-Object System.Windows.Media.GradientStop((Convert-FromHexColor "#52FFFFFF"), 0.0)))
    $rimBrush.GradientStops.Add((New-Object System.Windows.Media.GradientStop((Convert-FromHexColor "#382DD4BF"), 0.45)))
    $rimBrush.GradientStops.Add((New-Object System.Windows.Media.GradientStop((Convert-FromHexColor "#1EFFFFFF"), 1.0)))
    if ($rimBrush.CanFreeze) { $rimBrush.Freeze() }

    return @{
        Id = "spatial"
        CardBg = $cardBrush
        CardBorder = $rimBrush
        ShadowColor = (Convert-FromHexColor "#000000")
        ShadowOpacity = 0.56
        HeaderFg = (New-ColorBrush "#5EEAD4")
        WinHeaderFg = (New-ColorBrush "#5EEAD4")
        PillBg = (New-ColorBrush "#22FFFFFF")
        PillFg = (New-ColorBrush "#CBD5E1")
        PillHover = (New-ColorBrush "#36FFFFFF")
        Ink = (New-ColorBrush "#F8FAFC")
        Muted = (New-ColorBrush "#94A3B8")
        SpokenBg = (New-ColorBrush "#16FFFFFF")
        SpokenBorder = (New-ColorBrush "#22FFFFFF")
        SpokenFg = (New-ColorBrush "#E2E8F0")
        CodeBg = (New-ColorBrush "#9E060B14")
        CodeBorder = (New-ColorBrush "#24FFFFFF")
        CodeFg = (New-ColorBrush "#F1F5F9")
        PrimaryBg = (New-ColorBrush "#FFF8FAFC")
        PrimaryBorder = (New-ColorBrush "#FFFFFFFF")
        PrimaryFg = (New-ColorBrush "#09090B")
        PrimaryHover = (New-ColorBrush "#FFFFFFFF")
        SecBg = (New-ColorBrush "#1CFFFFFF")
        SecBorder = (New-ColorBrush "#2CFFFFFF")
        SecFg = (New-ColorBrush "#F8FAFC")
        SecHover = (New-ColorBrush "#30FFFFFF")
        Accent = (New-ColorBrush "#2DD4BF")
        OkFg = (New-ColorBrush "#5EEAD4")
        WarnFg = (New-ColorBrush "#FCD34D")
        ErrFg = (New-ColorBrush "#FCA5A5")
        MenuBg = (New-ColorBrush "#F2111B2B")
        MenuBorder = (New-ColorBrush "#33FFFFFF")
        MenuHover = (New-ColorBrush "#26FFFFFF")
        MenuSep = (New-ColorBrush "#1EFFFFFF")
        ActiveChipBg = (New-ColorBrush "#FF2DD4BF")
        ActiveChipFg = (New-ColorBrush "#FF07111A")
    }
}

function Set-RoundedButtonTemplate([System.Windows.Controls.Button]$btn, $bg, $border, $fg, $hoverBg, [double]$radius) {
    $btn.Background = $bg
    $btn.Foreground = $fg
    $btn.BorderBrush = $border

    $tpl = New-Object System.Windows.Controls.ControlTemplate([System.Windows.Controls.Button])
    $bdFactory = New-Object System.Windows.FrameworkElementFactory([System.Windows.Controls.Border])
    $bdFactory.Name = "Bd"
    $bdFactory.SetValue([System.Windows.Controls.Border]::BackgroundProperty, $bg)
    $bdFactory.SetValue([System.Windows.Controls.Border]::BorderBrushProperty, $border)
    $bdFactory.SetValue([System.Windows.Controls.Border]::BorderThicknessProperty, $btn.BorderThickness)
    $bdFactory.SetValue([System.Windows.Controls.Border]::CornerRadiusProperty, [System.Windows.CornerRadius]::new($radius))
    $bdFactory.SetValue([System.Windows.Controls.Border]::PaddingProperty, $btn.Padding)

    $cpFactory = New-Object System.Windows.FrameworkElementFactory([System.Windows.Controls.ContentPresenter])
    $cpFactory.SetValue([System.Windows.FrameworkElement]::HorizontalAlignmentProperty, [System.Windows.HorizontalAlignment]::Center)
    $cpFactory.SetValue([System.Windows.FrameworkElement]::VerticalAlignmentProperty, [System.Windows.VerticalAlignment]::Center)
    $bdFactory.AppendChild($cpFactory)
    $tpl.VisualTree = $bdFactory

    $hoverTrig = New-Object System.Windows.Trigger
    $hoverTrig.Property = [System.Windows.UIElement]::IsMouseOverProperty
    $hoverTrig.Value = $true
    $hoverSetter = New-Object System.Windows.Setter([System.Windows.Controls.Border]::BackgroundProperty, $hoverBg, "Bd")
    $hoverTrig.Setters.Add($hoverSetter)
    $tpl.Triggers.Add($hoverTrig)

    $btn.Template = $tpl
}

function New-IconButtonContent([string]$glyph, [double]$size = 11.0) {
    $tb = New-Object System.Windows.Controls.TextBlock
    $tb.Text = $glyph
    $tb.FontFamily = $script:IconFont
    $tb.FontSize = $size
    $tb.HorizontalAlignment = [System.Windows.HorizontalAlignment]::Center
    $tb.VerticalAlignment = [System.Windows.VerticalAlignment]::Center
    return $tb
}

function New-PillButtonContent([string]$glyph, [string]$label, [double]$fontSize = 11.5) {
    $sp = New-Object System.Windows.Controls.StackPanel
    $sp.Orientation = [System.Windows.Controls.Orientation]::Horizontal
    $sp.VerticalAlignment = [System.Windows.VerticalAlignment]::Center
    if ($glyph) {
        $ic = New-Object System.Windows.Controls.TextBlock
        $ic.Text = $glyph
        $ic.FontFamily = $script:IconFont
        $ic.FontSize = $fontSize
        $ic.VerticalAlignment = [System.Windows.VerticalAlignment]::Center
        $ic.Margin = [System.Windows.Thickness]::new(0, 0, 5, 0)
        [void]$sp.Children.Add($ic)
    }
    $tx = New-Object System.Windows.Controls.TextBlock
    $tx.Text = $label
    $tx.FontFamily = $script:UiFont
    $tx.FontSize = $fontSize
    $tx.FontWeight = [System.Windows.FontWeights]::SemiBold
    $tx.VerticalAlignment = [System.Windows.VerticalAlignment]::Center
    $tx.TextTrimming = [System.Windows.TextTrimming]::CharacterEllipsis
    [void]$sp.Children.Add($tx)
    return $sp
}

function Get-VirtualScreenRect() {
    $vs = [System.Windows.Forms.SystemInformation]::VirtualScreen
    return @{
        Left = [double]$vs.Left
        Top = [double]$vs.Top
        Right = [double]($vs.Left + $vs.Width)
        Bottom = [double]($vs.Top + $vs.Height)
    }
}

function Resolve-SpritePathForState($st) {
    $mood = if ($st.companion_mood) { [string]$st.companion_mood } else { "idle" }
    if ($st.sprite_id -eq "pixelcat" -and $st.sprite_state_paths) {
        $prop = $st.sprite_state_paths.PSObject.Properties[$mood]
        if ($null -ne $prop -and $prop.Value -and (Test-Path -LiteralPath ([string]$prop.Value))) {
            return [string]$prop.Value
        }
        $idleProp = $st.sprite_state_paths.PSObject.Properties["idle"]
        if ($null -ne $idleProp -and $idleProp.Value -and (Test-Path -LiteralPath ([string]$idleProp.Value))) {
            return [string]$idleProp.Value
        }
    }
    return [string]$st.sprite_path
}

function Update-SpriteImage([string]$path) {
    if ($path -eq $script:LastSpritePath -and $null -ne $script:SpriteImage.Source) {
        return
    }
    if (-not $path -or -not (Test-Path -LiteralPath $path)) {
        $script:SpriteImage.Source = $null
        $script:LastSpritePath = ""
        return
    }
    try {
        $bi = New-Object System.Windows.Media.Imaging.BitmapImage
        $bi.BeginInit()
        $bi.CacheOption = [System.Windows.Media.Imaging.BitmapCacheOption]::OnLoad
        $bi.CreateOptions = [System.Windows.Media.Imaging.BitmapCreateOptions]::IgnoreImageCache
        $bi.UriSource = New-Object Uri($path, [System.UriKind]::Absolute)
        $bi.EndInit()
        if ($bi.CanFreeze) { $bi.Freeze() }
        $script:SpriteImage.Source = $bi
        $script:LastSpritePath = $path
        Update-TrayIconFromFile $path
    } catch {
        $script:SpriteImage.Source = $null
        $script:LastSpritePath = ""
    }
}

$script:LastTrayIconPath = ""
$script:NotifyIcon = New-Object System.Windows.Forms.NotifyIcon
$script:NotifyIcon.Text = "Speak to Learn Companion"
$script:NotifyIcon.Icon = [System.Drawing.SystemIcons]::Application
$script:NotifyIcon.Visible = $true

function Update-TrayIconFromFile([string]$pngPath) {
    if ($pngPath -eq $script:LastTrayIconPath) { return }
    if (-not $pngPath -or -not (Test-Path -LiteralPath $pngPath)) { return }
    try {
        $bmp = New-Object System.Drawing.Bitmap($pngPath)
        $scaled = New-Object System.Drawing.Bitmap($bmp, 32, 32)
        $hIcon = $scaled.GetHicon()
        $newIcon = [System.Drawing.Icon]::FromHandle($hIcon)
        $oldIcon = $script:NotifyIcon.Icon
        $script:NotifyIcon.Icon = $newIcon.Clone()
        $newIcon.Dispose()
        $scaled.Dispose()
        $bmp.Dispose()
        $script:LastTrayIconPath = $pngPath
        if ($null -ne $oldIcon -and $oldIcon -ne [System.Drawing.SystemIcons]::Application) {
            try { $oldIcon.Dispose() } catch {}
        }
    } catch {
    }
}

function Apply-ClickThroughLock([bool]$enabled) {
    $spriteHelper = New-Object System.Windows.Interop.WindowInteropHelper($script:SpriteWin)
    $bubbleHelper = New-Object System.Windows.Interop.WindowInteropHelper($script:BubbleWin)
    [StlWin32Style]::SetClickThrough($spriteHelper.Handle, $enabled)
    [StlWin32Style]::SetClickThrough($bubbleHelper.Handle, $enabled)
    if ($enabled) {
        $script:SpriteWin.Opacity = 0.58
        $script:BubbleWin.Opacity = 0.58
        $script:LockBadge.Visibility = [System.Windows.Visibility]::Visible
    } else {
        $script:SpriteWin.Opacity = 1.0
        $script:BubbleWin.Opacity = 1.0
        $script:LockBadge.Visibility = [System.Windows.Visibility]::Collapsed
    }
}

function Update-SpritePositionForEdgePeek($st) {
    if ($script:IsDraggingSprite) { return }
    $winSize = $script:CurrentSpriteWinSize
    $vs = Get-VirtualScreenRect
    $targetY = [double]$st.y
    if ([bool]$st.edge_peek) {
        $script:EdgePeekActive = $true
        $targetX = if ($script:SpriteHovered -or [bool]$st.bubble_open) {
            $vs.Right - $winSize - 10.0
        } else {
            $vs.Right - 48.0
        }
    } else {
        $script:EdgePeekActive = $false
        $targetX = [double]$st.x
    }
    $script:SpriteWin.Left = $targetX
    $script:SpriteWin.Top = $targetY
}

function Reposition-BubbleWindow() {
    if ($null -eq $script:State) { return }
    $script:BubbleWin.UpdateLayout()
    $bw = if ($script:BubbleWin.ActualWidth -gt 40) { $script:BubbleWin.ActualWidth } else { 444.0 }
    $bh = if ($script:BubbleWin.ActualHeight -gt 40) { $script:BubbleWin.ActualHeight } else { 300.0 }
    $vs = Get-VirtualScreenRect
    $sx = $script:SpriteWin.Left
    $sy = $script:SpriteWin.Top
    $ss = $script:CurrentSpriteWinSize
    $gap = 2.0

    $bx = $sx - $bw - $gap
    if ($bx -lt ($vs.Left + 4)) {
        $candRight = $sx + $ss + $gap
        if (($candRight + $bw) -le ($vs.Right - 4)) {
            $bx = $candRight
        } else {
            $bx = [Math]::Max($vs.Left + 4, [Math]::Min($vs.Right - $bw - 4, $sx - ($bw / 2.0)))
        }
    }
    $by = $sy + $ss - $bh - 6.0
    $by = [Math]::Max($vs.Top + 4, [Math]::Min($vs.Bottom - $bh - 42, $by))

    $script:BubbleWin.Left = $bx
    $script:BubbleWin.Top = $by
}

function Apply-BubbleModeVisibility($st, $tokens) {
    $hasEntry = [bool]$st.has_entry
    $mode = $script:BubbleMode

    $coachAct = ($mode -eq "coach")
    $quizAct = ($mode -eq "quiz")
    $compAct = ($mode -eq "compass")

    $ml = $st.mode_labels
    $coachLbl = if ($ml -and $ml.coach) { [string]$ml.coach } else { "Coach" }
    $quizLbl = if ($ml -and $ml.quiz) { [string]$ml.quiz } else { "5s Quiz" }
    $compLbl = if ($ml -and $ml.compass) { [string]$ml.compass } else { "Compass" }

    $script:TabModeCoach.Content = (New-PillButtonContent $script:GlyphBubble $coachLbl 11)
    Set-RoundedButtonTemplate $script:TabModeCoach $(if ($coachAct) { $tokens.ActiveChipBg } else { $tokens.PillBg }) $(if ($coachAct) { $tokens.ActiveChipBg } else { $tokens.SpokenBorder }) $(if ($coachAct) { $tokens.ActiveChipFg } else { $tokens.PillFg }) $tokens.PillHover 8

    $script:TabModeQuiz.Content = (New-PillButtonContent $script:GlyphQuiz $quizLbl 11)
    Set-RoundedButtonTemplate $script:TabModeQuiz $(if ($quizAct) { $tokens.ActiveChipBg } else { $tokens.PillBg }) $(if ($quizAct) { $tokens.ActiveChipBg } else { $tokens.SpokenBorder }) $(if ($quizAct) { $tokens.ActiveChipFg } else { $tokens.PillFg }) $tokens.PillHover 8

    $script:TabModeCompass.Content = (New-PillButtonContent $script:GlyphCompass $compLbl 11)
    Set-RoundedButtonTemplate $script:TabModeCompass $(if ($compAct) { $tokens.ActiveChipBg } else { $tokens.PillBg }) $(if ($compAct) { $tokens.ActiveChipBg } else { $tokens.SpokenBorder }) $(if ($compAct) { $tokens.ActiveChipFg } else { $tokens.PillFg }) $tokens.PillHover 8

    $script:EmptyPanel.Visibility = [System.Windows.Visibility]::Collapsed
    $script:EntryPanel.Visibility = [System.Windows.Visibility]::Collapsed
    $script:QuizPanel.Visibility = [System.Windows.Visibility]::Collapsed
    $script:CompassPanel.Visibility = [System.Windows.Visibility]::Collapsed

    if ($compAct) {
        $script:CompassPanel.Visibility = [System.Windows.Visibility]::Visible
        return
    }
    if (-not $hasEntry) {
        $script:EmptyPanel.Visibility = [System.Windows.Visibility]::Visible
        return
    }
    if ($quizAct) {
        $script:QuizPanel.Visibility = [System.Windows.Visibility]::Visible
        if ($script:QuizRevealed) {
            $script:QuizHiddenBox.Visibility = [System.Windows.Visibility]::Collapsed
            $script:QuizAnswerPanel.Visibility = [System.Windows.Visibility]::Visible
        } else {
            $script:QuizHiddenBox.Visibility = [System.Windows.Visibility]::Visible
            $script:QuizAnswerPanel.Visibility = [System.Windows.Visibility]::Collapsed
        }
        return
    }
    $script:EntryPanel.Visibility = [System.Windows.Visibility]::Visible
}

function Apply-StateToUi($st) {
    $script:State = $st
    $tokens = Get-ThemeTokens ([string]$st.theme)

    # Reset quiz flip when entry changes
    $curEid = [string]$st.entry_id
    if ($curEid -ne $script:LastEntryId) {
        $script:LastEntryId = $curEid
        $script:QuizRevealed = $false
    }

    # Copy requested text from Python (used for Compass custom prompts)
    if ($null -ne $st.clipboard_seq -and [int]$st.clipboard_seq -gt 0 -and [int]$st.clipboard_seq -ne $script:LastClipboardSeq) {
        $script:LastClipboardSeq = [int]$st.clipboard_seq
        if ([string]$st.clipboard_text) {
            try { [System.Windows.Clipboard]::SetText([string]$st.clipboard_text) } catch {}
        }
    }

    # Topmost
    $topVal = [bool]$st.topmost
    $script:SpriteWin.Topmost = $topVal
    $script:BubbleWin.Topmost = $topVal
    $script:MenuWin.Topmost = $topVal

    # Size scaling (S=84 / M=116 / L=148)
    $imgPx = if ($st.size_px) { [double]$st.size_px } else { 116.0 }
    if ($imgPx -lt 72.0) { $imgPx = 84.0 }
    $winPx = $imgPx + 32.0
    $script:CurrentSpriteWinSize = $winPx
    $script:SpriteWin.Width = $winPx
    $script:SpriteWin.Height = $winPx
    $script:SpriteImage.Width = $imgPx
    $script:SpriteImage.Height = $imgPx

    # Edge Peek & Position
    Update-SpritePositionForEdgePeek $st

    # Resolve 4-state pixelcat frame or 3D/custom PNG
    $resolvedPath = Resolve-SpritePathForState $st
    Update-SpriteImage $resolvedPath

    $dotColor = if ($st.session -and $st.session.color) { [string]$st.session.color } else { "#94A3B8" }
    $script:SpriteStatusDot.Fill = (New-ColorBrush $dotColor)

    $isPaused = [bool]$st.paused
    $isSleepMood = ([string]$st.companion_mood -eq "sleep")
    Start-IdleBobAnimation ($isPaused -or $isSleepMood)

    if ($isPaused) {
        $script:SpriteImage.Opacity = 0.68
        $script:StatusDotWrap.Visibility = [System.Windows.Visibility]::Collapsed
        $script:PausedBadge.Visibility = [System.Windows.Visibility]::Visible
    } else {
        $script:SpriteImage.Opacity = 1.0
        $script:StatusDotWrap.Visibility = [System.Windows.Visibility]::Visible
        $script:PausedBadge.Visibility = [System.Windows.Visibility]::Collapsed
    }

    # Progress pill (hover ambient)
    $mastered = [int]$st.mastered_count
    $total = [int]$st.total_entries
    $script:ProgressPillText.Text = "{0}/{1}" -f $mastered, $total
    if ([int]$st.due_count -gt 0 -and [string]$st.due_label) {
        $script:ProgressPillText.Text = ("{0}/{1} | {2}" -f $mastered, $total, [string]$st.due_label)
    }
    $script:ProgressPill.Visibility = if ($script:SpriteHovered -and $total -gt 0) {
        [System.Windows.Visibility]::Visible
    } else {
        [System.Windows.Visibility]::Collapsed
    }

    # Visibility before Win32 handle manipulation
    if ([bool]$st.visible) {
        if ($script:SpriteWin.Visibility -ne [System.Windows.Visibility]::Visible) {
            $script:SpriteWin.Show()
        }
    } else {
        if ($script:SpriteWin.Visibility -eq [System.Windows.Visibility]::Visible) {
            $script:SpriteWin.Hide()
        }
    }

    # Bubble styling
    $script:BubbleCard.Background = $tokens.CardBg
    $script:BubbleCard.BorderBrush = $tokens.CardBorder
    $script:BubbleCard.BorderThickness = [System.Windows.Thickness]::new(1.5)
    $script:GoldBadge.Visibility = [System.Windows.Visibility]::Collapsed
    $script:BubbleShadow.Color = $tokens.ShadowColor
    $script:BubbleShadow.Opacity = $tokens.ShadowOpacity

    $isWin = [bool]$st.is_win
    $hdrBrush = if ($isWin) { $tokens.WinHeaderFg } else { $tokens.HeaderFg }
    $script:HeaderIcon.Text = if ($isWin) { $script:GlyphSpark } else { $script:GlyphBubble }
    $script:HeaderIcon.Foreground = $hdrBrush
    $script:HeaderText.Text = [string]$st.header_text
    $script:HeaderText.Foreground = $hdrBrush

    # Grouped Counter < 01/12 >
    if ($total -gt 0) {
        $script:CounterGroup.Visibility = [System.Windows.Visibility]::Visible
        $script:CounterGroup.Background = $tokens.PillBg
        $script:CounterGroup.BorderBrush = $tokens.SpokenBorder
        $script:CounterText.Text = ("{0:D2}/{1:D2}" -f [int]$st.entry_number, $total)
        $script:CounterText.Foreground = $tokens.PillFg
        $script:BtnPrev.Content = (New-IconButtonContent $script:GlyphPrev 9.5)
        $script:BtnNext.Content = (New-IconButtonContent $script:GlyphNext 9.5)
        Set-RoundedButtonTemplate $script:BtnPrev $tokens.PillBg $tokens.PillBg $tokens.PillFg $tokens.PillHover 9
        Set-RoundedButtonTemplate $script:BtnNext $tokens.PillBg $tokens.PillBg $tokens.PillFg $tokens.PillHover 9
        $showNav = ($total -gt 1)
        $script:BtnPrev.Visibility = if ($showNav) { [System.Windows.Visibility]::Visible } else { [System.Windows.Visibility]::Collapsed }
        $script:BtnNext.Visibility = if ($showNav) { [System.Windows.Visibility]::Visible } else { [System.Windows.Visibility]::Collapsed }
    } else {
        $script:CounterGroup.Visibility = [System.Windows.Visibility]::Collapsed
    }

    # Header utility icons (Pin, Pause/Resume, Close)
    $pinBg = if ([bool]$st.bubble_pinned) { $tokens.Accent } else { $tokens.PillBg }
    $pinFg = if ([bool]$st.bubble_pinned) { $tokens.ActiveChipFg } else { $tokens.PillFg }
    $script:BtnPin.Content = (New-IconButtonContent $script:GlyphPin 10.5)
    Set-RoundedButtonTemplate $script:BtnPin $pinBg $pinBg $pinFg $tokens.PillHover 12

    $pauseGlyph = if ($isPaused) { $script:GlyphPlay } else { $script:GlyphPause }
    $pauseFg = if ($isPaused) { $tokens.WarnFg } else { $tokens.PillFg }
    $script:BtnPause.Content = (New-IconButtonContent $pauseGlyph 10.5)
    Set-RoundedButtonTemplate $script:BtnPause $tokens.PillBg $tokens.PillBg $pauseFg $tokens.PillHover 12

    $script:BtnClose.Content = (New-IconButtonContent $script:GlyphClose 10.5)
    Set-RoundedButtonTemplate $script:BtnClose $tokens.PillBg $tokens.PillBg $tokens.PillFg $tokens.PillHover 12

    # Populate Coach & Quiz content
    if ([bool]$st.has_entry) {
        $script:EntryTitle.Text = [string]$st.entry_title
        $script:EntryTitle.Foreground = $tokens.Ink

        if ([string]$st.spoken_text) {
            $script:SpokenBox.Visibility = [System.Windows.Visibility]::Visible
            $script:SpokenBox.Background = $tokens.SpokenBg
            $script:SpokenBox.BorderBrush = $tokens.SpokenBorder
            $script:SpokenText.Text = [string]$st.spoken_text
            $script:SpokenText.Foreground = $tokens.SpokenFg
            if ([bool]$st.has_loc) {
                $script:ToggleOrigText.Visibility = [System.Windows.Visibility]::Visible
                $script:ToggleOrigText.Text = [string]$st.toggle_orig_label
                $script:ToggleOrigText.Foreground = $tokens.Accent
            } else {
                $script:ToggleOrigText.Visibility = [System.Windows.Visibility]::Collapsed
            }
        } else {
            $script:SpokenBox.Visibility = [System.Windows.Visibility]::Collapsed
        }

        $script:UpgradeLabel.Text = [string]$st.upgrade_label
        $script:UpgradeLabel.Foreground = $tokens.Muted
        $script:CodeBox.Background = $tokens.CodeBg
        $script:CodeBox.BorderBrush = $tokens.CodeBorder
        $script:PromptCodeText.Text = [string]$st.prompt_text
        $script:PromptCodeText.Foreground = $tokens.CodeFg

        $script:BtnCopy.Content = (New-PillButtonContent $script:GlyphCopy ([string]$st.copy_label) 11)
        Set-RoundedButtonTemplate $script:BtnCopy $tokens.PrimaryBg $tokens.PrimaryBorder $tokens.PrimaryFg $tokens.PrimaryHover 15

        $isMast = [bool]$st.entry_mastered
        $mGlyph = if ($isMast) { $script:GlyphCheck } else { $script:GlyphSpark }
        $mBg = if ($isMast) { $tokens.ActiveChipBg } else { $tokens.SecBg }
        $mFg = if ($isMast) { $tokens.ActiveChipFg } else { $tokens.SecFg }
        $mBd = if ($isMast) { $tokens.ActiveChipBg } else { $tokens.SecBorder }
        $script:BtnMaster.Content = (New-PillButtonContent $mGlyph ([string]$st.mastered_label) 11)
        Set-RoundedButtonTemplate $script:BtnMaster $mBg $mBd $mFg $tokens.SecHover 15

        $script:BtnObsidian.Content = (New-PillButtonContent $script:GlyphImport ([string]$st.obsidian_label) 11)
        Set-RoundedButtonTemplate $script:BtnObsidian $tokens.SecBg $tokens.SecBorder $tokens.SecFg $tokens.SecHover 15

        $script:BtnWeb.Content = (New-PillButtonContent $script:GlyphGlobe ([string]$st.web_label) 11)
        Set-RoundedButtonTemplate $script:BtnWeb $tokens.SecBg $tokens.SecBorder $tokens.SecFg $tokens.SecHover 15

        # Quiz panel binding
        $qz = $st.quiz
        $sr = $st.srs
        $againLbl = if ($sr -and $sr.again_label) { [string]$sr.again_label } else { "Again [1]" }
        $goodLbl = if ($sr -and $sr.good_label) { [string]$sr.good_label } else { "Good [2]" }
        $easyLbl = if ($sr -and $sr.easy_label) { [string]$sr.easy_label } else { "Easy [3]" }
        $script:QuizQuestionText.Text = if ($qz -and $qz.recall_q) { [string]$qz.recall_q } else { "How would you say this as a pro prompt?" }
        $script:QuizQuestionText.Foreground = $tokens.Ink
        $script:QuizCueBox.Background = $tokens.SpokenBg
        $script:QuizCueBox.BorderBrush = $tokens.SpokenBorder
        $script:QuizCueText.Text = if ([string]$st.spoken_text) { [string]$st.spoken_text } else { [string]$st.entry_title }
        $script:QuizCueText.Foreground = $tokens.SpokenFg
        $script:QuizHiddenBox.Background = $tokens.CodeBg
        $script:QuizHiddenBox.BorderBrush = $tokens.CodeBorder
        $script:QuizHiddenHint.Text = if ($qz -and $qz.prompt_hint) { [string]$qz.prompt_hint } else { "Recall the pro term first, then flip." }
        $script:QuizHiddenHint.Foreground = $tokens.Muted
        $revLbl = if ($qz -and $qz.reveal_label) { [string]$qz.reveal_label } else { "Flip (Space)" }
        $script:BtnQuizReveal.Content = (New-PillButtonContent $script:GlyphQuiz $revLbl 11)
        Set-RoundedButtonTemplate $script:BtnQuizReveal $tokens.PrimaryBg $tokens.PrimaryBorder $tokens.PrimaryFg $tokens.PrimaryHover 15
        $script:QuizAnswerTitle.Text = [string]$st.entry_title
        $script:QuizAnswerTitle.Foreground = $tokens.Accent
        $script:QuizAnswerBox.Background = $tokens.CodeBg
        $script:QuizAnswerBox.BorderBrush = $tokens.CodeBorder
        $script:QuizAnswerCode.Text = [string]$st.prompt_text
        $script:QuizAnswerCode.Foreground = $tokens.CodeFg
        $script:BtnQuizAgain.Content = (New-PillButtonContent "" $againLbl 11)
        Set-RoundedButtonTemplate $script:BtnQuizAgain $tokens.SecBg $tokens.ErrFg $tokens.ErrFg $tokens.SecHover 15
        $script:BtnQuizGood.Content = (New-PillButtonContent "" $goodLbl 11)
        Set-RoundedButtonTemplate $script:BtnQuizGood $tokens.PrimaryBg $tokens.PrimaryBorder $tokens.PrimaryFg $tokens.PrimaryHover 15
        $script:BtnQuizEasy.Content = (New-PillButtonContent "" $easyLbl 11)
        Set-RoundedButtonTemplate $script:BtnQuizEasy $tokens.SecBg $tokens.OkFg $tokens.OkFg $tokens.SecHover 15

        # Mythic Gold Foil accent (warm gold border + star seal)
        if ([bool]$st.entry_gold_foil) {
            $script:BubbleCard.BorderBrush = (New-ColorBrush "#D4A017")
            $script:BubbleCard.BorderThickness = [System.Windows.Thickness]::new(2.4)
            $script:GoldBadge.Visibility = [System.Windows.Visibility]::Visible
            $script:GoldBadgeText.Text = if ($sr -and $sr.gold_badge) { [string]$sr.gold_badge } else { "GOLD FOIL" }
        }
    } else {
        $script:EmptyTitle.Text = [string]$st.empty_title
        $script:EmptyTitle.Foreground = $tokens.Ink
        $script:EmptyBody.Text = [string]$st.empty_body
        $script:EmptyBody.Foreground = $tokens.Muted
        $script:BtnSyncAllEmpty.Content = (New-PillButtonContent $script:GlyphSync ([string]$st.sync_all_label) 11)
        Set-RoundedButtonTemplate $script:BtnSyncAllEmpty $tokens.PrimaryBg $tokens.PrimaryBorder $tokens.PrimaryFg $tokens.PrimaryHover 15
        $script:BtnWebEmpty.Content = (New-PillButtonContent $script:GlyphGlobe ([string]$st.web_label) 11)
        Set-RoundedButtonTemplate $script:BtnWebEmpty $tokens.SecBg $tokens.SecBorder $tokens.SecFg $tokens.SecHover 15
    }

    # Compass quick industry buttons
    $cp = $st.compass
    $script:CompassTitle.Text = if ($cp -and $cp.title) { [string]$cp.title } else { "Quick Term Compass" }
    $script:CompassTitle.Foreground = $tokens.Ink
    $script:CompassHint.Text = if ($cp -and $cp.hint) { [string]$cp.hint } else { "1-click copy AI field-mapper prompt:" }
    $script:CompassHint.Foreground = $tokens.Muted
    $script:CompassGrid.Children.Clear()
    if ($st.atlas_quick_fields) {
        foreach ($fld in $st.atlas_quick_fields) {
            $fb = New-Object System.Windows.Controls.Button
            $fb.Height = 32
            $fb.Margin = [System.Windows.Thickness]::new(0, 0, 5, 5)
            $fb.Padding = [System.Windows.Thickness]::new(8, 0, 8, 0)
            $fb.BorderThickness = [System.Windows.Thickness]::new(1)
            $fb.Cursor = [System.Windows.Input.Cursors]::Hand
            $fb.Focusable = $false
            $fb.Content = (New-PillButtonContent $script:GlyphCompass ([string]$fld.label) 11)
            Set-RoundedButtonTemplate $fb $tokens.SecBg $tokens.SecBorder $tokens.SecFg $tokens.SecHover 9
            $fb.Tag = $fld
            $fb.Add_Click({
                param($sender, $e)
                $item = $sender.Tag
                if ($null -ne $item -and [string]$item.prompt) {
                    try { [System.Windows.Clipboard]::SetText([string]$item.prompt) } catch {}
                }
                $topic = if ($null -ne $item -and [string]$item.topic) { [string]$item.topic } else { "general" }
                Emit-Json @{ action = "atlas_quick_prompt"; field = $topic }
            })
            [void]$script:CompassGrid.Children.Add($fb)
        }
    }

    Apply-BubbleModeVisibility $st $tokens

    # Ephemeral status toast
    if ([string]$st.status_message) {
        $script:StatusBanner.Visibility = [System.Windows.Visibility]::Visible
        $script:StatusBanner.Text = [string]$st.status_message
        if ($st.status_kind -eq "error") {
            $script:StatusBanner.Foreground = $tokens.ErrFg
        } elseif ($st.status_kind -eq "warn") {
            $script:StatusBanner.Foreground = $tokens.WarnFg
        } else {
            $script:StatusBanner.Foreground = $tokens.OkFg
        }
    } else {
        $script:StatusBanner.Visibility = [System.Windows.Visibility]::Collapsed
    }

    # Compact footer bar with progress bar + shield icon tooltip
    $script:AgentBar.Background = $tokens.PillBg
    $script:AgentBar.BorderBrush = $tokens.SpokenBorder
    $script:AgentBarDot.Fill = (New-ColorBrush $dotColor)
    $script:AgentBarText.Text = if ($st.session -and $st.session.badge_text_clean) { [string]$st.session.badge_text_clean } else { "" }
    $script:AgentBarText.Foreground = $tokens.PillFg
    $script:ProgTrack.Background = $tokens.SpokenBorder
    $script:ProgFill.Background = $tokens.Accent
    $pct = if ($total -gt 0) { [Math]::Min(1.0, [double]$mastered / [double]$total) } else { 0.0 }
    $script:ProgFill.Width = [Math]::Round($pct * 46.0)
    $script:ProgLabel.Text = "{0}/{1}" -f $mastered, $total
    $script:ProgLabel.Foreground = $tokens.Muted
    $script:TimerText.Text = [string]$st.timer_text
    $script:TimerText.Foreground = $tokens.Muted

    $script:PrivacyIcon.Text = $script:GlyphShield
    $script:PrivacyIcon.Foreground = $tokens.OkFg
    $script:ShieldChip.ToolTip = if ($st.shield_tooltip) { [string]$st.shield_tooltip } else { [string]$st.privacy_text }

    # Bubble show/hide
    if ([bool]$st.visible -and [bool]$st.bubble_open) {
        $wasHidden = ($script:BubbleWin.Visibility -ne [System.Windows.Visibility]::Visible)
        $script:BubbleWin.Show()
        Reposition-BubbleWindow
        if ($wasHidden) {
            $fade = New-Object System.Windows.Media.Animation.DoubleAnimation(0.0, 1.0, [System.Windows.Duration]::new([TimeSpan]::FromMilliseconds(150)))
            $script:BubbleCard.BeginAnimation([System.Windows.UIElement]::OpacityProperty, $fade)
        }
    } else {
        if ($script:BubbleWin.Visibility -eq [System.Windows.Visibility]::Visible) {
            $script:BubbleWin.Hide()
        }
    }

    # Apply Win32 click-through state AFTER windows exist
    Apply-ClickThroughLock ([bool]$st.click_through)

    # Trigger squash-and-stretch celebration hop or petting heart
    if ($null -ne $st.quiz_seq -and [int]$st.quiz_seq -ne $script:LastQuizSeq) {
        $initQz = ($script:LastQuizSeq -eq -1)
        $script:LastQuizSeq = [int]$st.quiz_seq
        if (-not $initQz -and [int]$st.quiz_seq -gt 0) {
            $script:BubbleMode = "quiz"
            $script:QuizRevealed = $false
            Apply-BubbleModeVisibility $st $tokens
        }
    }
    if ($null -ne $st.pet_seq -and [int]$st.pet_seq -ne $script:LastPetSeq) {
        $initPet = ($script:LastPetSeq -eq -1)
        $script:LastPetSeq = [int]$st.pet_seq
        if (-not $initPet -and [int]$st.pet_seq -gt 0) {
            Play-CelebrationHop $true
        }
    }
    if ($null -ne $st.eureka_seq -and [int]$st.eureka_seq -ne $script:LastEurekaSeq) {
        $initEur = ($script:LastEurekaSeq -eq -1)
        $script:LastEurekaSeq = [int]$st.eureka_seq
        if (-not $initEur -and [int]$st.eureka_seq -gt 0) {
            Play-CelebrationHop $false
        }
    }

    if ($script:MenuWin.Visibility -eq [System.Windows.Visibility]::Visible) {
        Build-MenuContents
    }
}

function Add-MenuSeparator($tokens) {
    $sep = New-Object System.Windows.Controls.Border
    $sep.Height = 1
    $sep.Margin = [System.Windows.Thickness]::new(6, 4, 6, 4)
    $sep.Background = $tokens.MenuSep
    [void]$script:MenuItemsPanel.Children.Add($sep)
}

function New-MenuButtonRow([string]$glyph, [string]$label, $tokens, [bool]$active, [scriptblock]$onClick) {
    $btn = New-Object System.Windows.Controls.Button
    $btn.Padding = [System.Windows.Thickness]::new(10, 6.5, 10, 6.5)
    $btn.Margin = [System.Windows.Thickness]::new(0, 1, 0, 1)
    $btn.BorderThickness = [System.Windows.Thickness]::new(0)
    $btn.Cursor = [System.Windows.Input.Cursors]::Hand
    $btn.Focusable = $false
    $btn.HorizontalContentAlignment = [System.Windows.HorizontalAlignment]::Stretch

    $grid = New-Object System.Windows.Controls.Grid
    $c0 = New-Object System.Windows.Controls.ColumnDefinition; $c0.Width = [System.Windows.GridLength]::Auto
    $c1 = New-Object System.Windows.Controls.ColumnDefinition; $c1.Width = [System.Windows.GridLength]::new(1, [System.Windows.GridUnitType]::Star)
    $c2 = New-Object System.Windows.Controls.ColumnDefinition; $c2.Width = [System.Windows.GridLength]::Auto
    [void]$grid.ColumnDefinitions.Add($c0)
    [void]$grid.ColumnDefinitions.Add($c1)
    [void]$grid.ColumnDefinitions.Add($c2)

    $ic = New-Object System.Windows.Controls.TextBlock
    $ic.Text = $glyph
    $ic.FontFamily = $script:IconFont
    $ic.FontSize = 11.5
    $ic.Foreground = if ($active) { $tokens.Accent } else { $tokens.Muted }
    $ic.VerticalAlignment = [System.Windows.VerticalAlignment]::Center
    $ic.Margin = [System.Windows.Thickness]::new(0, 0, 8, 0)
    [System.Windows.Controls.Grid]::SetColumn($ic, 0)

    $tx = New-Object System.Windows.Controls.TextBlock
    $tx.Text = $label
    $tx.FontFamily = $script:UiFont
    $tx.FontSize = 11.5
    $tx.FontWeight = if ($active) { [System.Windows.FontWeights]::SemiBold } else { [System.Windows.FontWeights]::Normal }
    $tx.Foreground = $tokens.Ink
    $tx.VerticalAlignment = [System.Windows.VerticalAlignment]::Center
    $tx.TextTrimming = [System.Windows.TextTrimming]::CharacterEllipsis
    [System.Windows.Controls.Grid]::SetColumn($tx, 1)

    [void]$grid.Children.Add($ic)
    [void]$grid.Children.Add($tx)

    if ($active) {
        $chk = New-Object System.Windows.Controls.TextBlock
        $chk.Text = $script:GlyphCheck
        $chk.FontFamily = $script:IconFont
        $chk.FontSize = 10.5
        $chk.Foreground = $tokens.Accent
        $chk.VerticalAlignment = [System.Windows.VerticalAlignment]::Center
        $chk.Margin = [System.Windows.Thickness]::new(6, 0, 0, 0)
        [System.Windows.Controls.Grid]::SetColumn($chk, 2)
        [void]$grid.Children.Add($chk)
    }

    $btn.Content = $grid

    $bgBrush = (New-ColorBrush "#00000000")
    $tpl = New-Object System.Windows.Controls.ControlTemplate([System.Windows.Controls.Button])
    $bdF = New-Object System.Windows.FrameworkElementFactory([System.Windows.Controls.Border])
    $bdF.Name = "MBd"
    $bdF.SetValue([System.Windows.Controls.Border]::BackgroundProperty, $bgBrush)
    $bdF.SetValue([System.Windows.Controls.Border]::CornerRadiusProperty, [System.Windows.CornerRadius]::new(8))
    $bdF.SetValue([System.Windows.Controls.Border]::PaddingProperty, $btn.Padding)
    $cpF = New-Object System.Windows.FrameworkElementFactory([System.Windows.Controls.ContentPresenter])
    $cpF.SetValue([System.Windows.FrameworkElement]::HorizontalAlignmentProperty, [System.Windows.HorizontalAlignment]::Stretch)
    $bdF.AppendChild($cpF)
    $tpl.VisualTree = $bdF
    $tr = New-Object System.Windows.Trigger
    $tr.Property = [System.Windows.UIElement]::IsMouseOverProperty
    $tr.Value = $true
    $tr.Setters.Add((New-Object System.Windows.Setter([System.Windows.Controls.Border]::BackgroundProperty, $tokens.MenuHover, "MBd")))
    $tpl.Triggers.Add($tr)
    $btn.Template = $tpl
    $btn.Add_Click($onClick)
    return $btn
}

function New-MenuTabButton([string]$glyph, [string]$label, [string]$tabId, $tokens) {
    $act = ($script:MenuTab -eq $tabId)
    $btn = New-Object System.Windows.Controls.Button
    $btn.Height = 27
    $btn.Margin = [System.Windows.Thickness]::new(2, 0, 2, 0)
    $btn.BorderThickness = [System.Windows.Thickness]::new(1)
    $btn.Cursor = [System.Windows.Input.Cursors]::Hand
    $btn.Focusable = $false
    $btn.Content = (New-PillButtonContent $glyph $label 11)
    Set-RoundedButtonTemplate $btn $(if ($act) { $tokens.ActiveChipBg } else { $tokens.PillBg }) $(if ($act) { $tokens.ActiveChipBg } else { $tokens.MenuBorder }) $(if ($act) { $tokens.ActiveChipFg } else { $tokens.Ink }) $tokens.MenuHover 8
    $btn.Tag = $tabId
    $btn.Add_Click({
        param($sender, $e)
        $script:MenuTab = [string]$sender.Tag
        Build-MenuContents
    })
    return $btn
}

function Build-MenuContents() {
    if ($null -eq $script:State) { return }
    $st = $script:State
    $m = $st.menu
    $tokens = Get-ThemeTokens ([string]$st.theme)
    $script:MenuCard.Background = $tokens.MenuBg
    $script:MenuCard.BorderBrush = $tokens.MenuBorder
    $script:MenuShadow.Color = $tokens.ShadowColor
    $script:MenuShadow.Opacity = $tokens.ShadowOpacity
    $script:MenuItemsPanel.Children.Clear()

    # Compact Live Agent Identity Row
    $sessBorder = New-Object System.Windows.Controls.Border
    $sessBorder.CornerRadius = [System.Windows.CornerRadius]::new(9)
    $sessBorder.Padding = [System.Windows.Thickness]::new(9, 6, 9, 6)
    $sessBorder.Margin = [System.Windows.Thickness]::new(0, 0, 0, 7)
    $sessBorder.Background = $tokens.PillBg
    $sessGrid = New-Object System.Windows.Controls.Grid
    $sc0 = New-Object System.Windows.Controls.ColumnDefinition; $sc0.Width = [System.Windows.GridLength]::Auto
    $sc1 = New-Object System.Windows.Controls.ColumnDefinition; $sc1.Width = [System.Windows.GridLength]::new(1, [System.Windows.GridUnitType]::Star)
    [void]$sessGrid.ColumnDefinitions.Add($sc0)
    [void]$sessGrid.ColumnDefinitions.Add($sc1)
    $dotColor = if ($st.session -and $st.session.color) { [string]$st.session.color } else { "#94A3B8" }
    $dot = New-Object System.Windows.Shapes.Ellipse
    $dot.Width = 7; $dot.Height = 7; $dot.Fill = (New-ColorBrush $dotColor)
    $dot.VerticalAlignment = [System.Windows.VerticalAlignment]::Center
    $dot.Margin = [System.Windows.Thickness]::new(0, 0, 7, 0)
    [System.Windows.Controls.Grid]::SetColumn($dot, 0)
    $sTx = New-Object System.Windows.Controls.TextBlock
    $sTx.Text = if ($st.session -and $st.session.badge_text_clean) { [string]$st.session.badge_text_clean } else { "" }
    $sTx.FontFamily = $script:UiFont; $sTx.FontSize = 11; $sTx.FontWeight = [System.Windows.FontWeights]::SemiBold
    $sTx.Foreground = $tokens.Ink; $sTx.TextTrimming = [System.Windows.TextTrimming]::CharacterEllipsis
    [System.Windows.Controls.Grid]::SetColumn($sTx, 1)
    [void]$sessGrid.Children.Add($dot)
    [void]$sessGrid.Children.Add($sTx)
    $sessBorder.Child = $sessGrid
    [void]$script:MenuItemsPanel.Children.Add($sessBorder)

    # 3-Tab KuroCat Segmented Bar (Look | Learn | System)
    $tabGrid = New-Object System.Windows.Controls.Grid
    $tabGrid.Margin = [System.Windows.Thickness]::new(0, 0, 0, 6)
    for ($i = 0; $i -lt 3; $i++) {
        $tc = New-Object System.Windows.Controls.ColumnDefinition
        $tc.Width = [System.Windows.GridLength]::new(1, [System.Windows.GridUnitType]::Star)
        [void]$tabGrid.ColumnDefinitions.Add($tc)
    }
    $lookLbl = if ($m.tab_look) { [string]$m.tab_look } else { "Look" }
    $learnLbl = if ($m.tab_learn) { [string]$m.tab_learn } else { "Learn" }
    $sysLbl = if ($m.tab_system) { [string]$m.tab_system } else { "System" }
    $tLook = New-MenuTabButton $script:GlyphTheme $lookLbl "look" $tokens
    $tLearn = New-MenuTabButton $script:GlyphBook $learnLbl "learn" $tokens
    $tSys = New-MenuTabButton $script:GlyphSettings $sysLbl "system" $tokens
    [System.Windows.Controls.Grid]::SetColumn($tLook, 0)
    [System.Windows.Controls.Grid]::SetColumn($tLearn, 1)
    [System.Windows.Controls.Grid]::SetColumn($tSys, 2)
    [void]$tabGrid.Children.Add($tLook)
    [void]$tabGrid.Children.Add($tLearn)
    [void]$tabGrid.Children.Add($tSys)
    [void]$script:MenuItemsPanel.Children.Add($tabGrid)

    Add-MenuSeparator $tokens

    if ($script:MenuTab -eq "look") {
        # Tab 1: Pixel Scholar Cat + 38 3D Mascots + Random + 4 Themes + S/M/L Size
        $isCat = ([string]$st.sprite_id -eq "pixelcat")
        $catLbl = "Pixel Scholar Cat (4-State)"
        if ($st.sprites -and $st.sprites.Count -gt 0 -and [string]$st.sprites[0].id -eq "pixelcat") {
            $catLbl = [string]$st.sprites[0].label
        }
        [void]$script:MenuItemsPanel.Children.Add((New-MenuButtonRow $script:GlyphCat $catLbl $tokens $isCat {
            $script:MenuWin.Hide()
            Emit-Json @{ action = "select_sprite"; id = "pixelcat" }
        }))
        [void]$script:MenuItemsPanel.Children.Add((New-MenuButtonRow $script:GlyphDice ([string]$m.random) $tokens $false {
            $script:MenuWin.Hide()
            Emit-Json @{ action = "random_sprite" }
        }))

        $spGlyph = if ($script:MenuSpritesExpanded) { $script:GlyphChevronD } else { $script:GlyphChevronR }
        $spriteHdr = New-MenuButtonRow $spGlyph ([string]$m.sprites) $tokens $script:MenuSpritesExpanded {
            $script:MenuSpritesExpanded = -not $script:MenuSpritesExpanded
            Build-MenuContents
        }
        [void]$script:MenuItemsPanel.Children.Add($spriteHdr)

        if ($script:MenuSpritesExpanded -and $st.sprites) {
            $sv = New-Object System.Windows.Controls.ScrollViewer
            $sv.MaxHeight = 165
            $sv.Margin = [System.Windows.Thickness]::new(10, 2, 2, 4)
            $sv.VerticalScrollBarVisibility = [System.Windows.Controls.ScrollBarVisibility]::Auto
            $spList = New-Object System.Windows.Controls.StackPanel
            foreach ($spItem in $st.sprites) {
                $sid = [string]$spItem.id
                if ($sid -eq "pixelcat") { continue }
                $slabel = [string]$spItem.label
                $isCur = ($sid -eq [string]$st.sprite_id)
                $r = New-MenuButtonRow " " $slabel $tokens $isCur { param($s, $e) }
                $r.Tag = $sid
                $r.Add_Click({
                    param($sender, $e)
                    $chosen = [string]$sender.Tag
                    $script:MenuWin.Hide()
                    Emit-Json @{ action = "select_sprite"; id = $chosen }
                })
                [void]$spList.Children.Add($r)
            }
            $sv.Content = $spList
            [void]$script:MenuItemsPanel.Children.Add($sv)
        }

        Add-MenuSeparator $tokens

        # 4 Themes 2x2 Grid
        $tHdr = New-Object System.Windows.Controls.TextBlock
        $tHdr.Text = [string]$m.theme
        $tHdr.FontFamily = $script:UiFont; $tHdr.FontSize = 10.5; $tHdr.FontWeight = [System.Windows.FontWeights]::SemiBold
        $tHdr.Foreground = $tokens.Muted; $tHdr.Margin = [System.Windows.Thickness]::new(8, 2, 8, 4)
        [void]$script:MenuItemsPanel.Children.Add($tHdr)

        $tGrid = New-Object System.Windows.Controls.Primitives.UniformGrid
        $tGrid.Columns = 2
        $tGrid.Margin = [System.Windows.Thickness]::new(4, 0, 4, 4)
        $themeDefs = @(
            @{ id = "storybook-day"; lbl = $(if ($m.theme_storybook_day) { [string]$m.theme_storybook_day } else { "Storybook Day" }) },
            @{ id = "storybook-night"; lbl = $(if ($m.theme_storybook_night) { [string]$m.theme_storybook_night } else { "Storybook Night" }) },
            @{ id = "spatial"; lbl = [string]$m.theme_spatial },
            @{ id = "swiss"; lbl = [string]$m.theme_swiss }
        )
        foreach ($td in $themeDefs) {
            $tb = New-Object System.Windows.Controls.Button
            $tb.Height = 26; $tb.Margin = [System.Windows.Thickness]::new(2, 2, 2, 2); $tb.BorderThickness = [System.Windows.Thickness]::new(1)
            $tb.Cursor = [System.Windows.Input.Cursors]::Hand; $tb.Focusable = $false
            $tb.Content = (New-PillButtonContent "" $td.lbl 10.5)
            $isAct = ([string]$st.theme -eq $td.id)
            Set-RoundedButtonTemplate $tb $(if ($isAct) { $tokens.ActiveChipBg } else { $tokens.PillBg }) $(if ($isAct) { $tokens.ActiveChipBg } else { $tokens.MenuBorder }) $(if ($isAct) { $tokens.ActiveChipFg } else { $tokens.Ink }) $tokens.MenuHover 7
            $tb.Tag = $td.id
            $tb.Add_Click({
                param($sender, $e)
                $tid = [string]$sender.Tag
                $script:MenuWin.Hide()
                Emit-Json @{ action = "select_theme"; id = $tid }
            })
            [void]$tGrid.Children.Add($tb)
        }
        [void]$script:MenuItemsPanel.Children.Add($tGrid)

        # Size S / M / L Segmented Control
        $szHdr = New-Object System.Windows.Controls.TextBlock
        $szLbl = if ($m.size_label) { [string]$m.size_label } else { "Mascot Size" }
        $szHdr.Text = $szLbl
        $szHdr.FontFamily = $script:UiFont; $szHdr.FontSize = 10.5; $szHdr.FontWeight = [System.Windows.FontWeights]::SemiBold
        $szHdr.Foreground = $tokens.Muted; $szHdr.Margin = [System.Windows.Thickness]::new(8, 4, 8, 4)
        [void]$script:MenuItemsPanel.Children.Add($szHdr)

        $szGrid = New-Object System.Windows.Controls.Primitives.UniformGrid
        $szGrid.Columns = 3
        $szGrid.Margin = [System.Windows.Thickness]::new(4, 0, 4, 2)
        $curSz = if ($st.size) { [string]$st.size } else { "m" }
        $szDefs = @(
            @{ id = "s"; lbl = $(if ($m.size_s) { [string]$m.size_s } else { "S" }) },
            @{ id = "m"; lbl = $(if ($m.size_m) { [string]$m.size_m } else { "M" }) },
            @{ id = "l"; lbl = $(if ($m.size_l) { [string]$m.size_l } else { "L" }) }
        )
        foreach ($sd in $szDefs) {
            $sb = New-Object System.Windows.Controls.Button
            $sb.Height = 25; $sb.Margin = [System.Windows.Thickness]::new(2, 0, 2, 0); $sb.BorderThickness = [System.Windows.Thickness]::new(1)
            $sb.Cursor = [System.Windows.Input.Cursors]::Hand; $sb.Focusable = $false
            $sb.Content = (New-PillButtonContent "" $sd.lbl 10.5)
            $isS = ($curSz -eq $sd.id)
            Set-RoundedButtonTemplate $sb $(if ($isS) { $tokens.ActiveChipBg } else { $tokens.PillBg }) $(if ($isS) { $tokens.ActiveChipBg } else { $tokens.MenuBorder }) $(if ($isS) { $tokens.ActiveChipFg } else { $tokens.Ink }) $tokens.MenuHover 7
            $sb.Tag = $sd.id
            $sb.Add_Click({
                param($sender, $e)
                $chosenSz = [string]$sender.Tag
                $script:MenuWin.Hide()
                Emit-Json @{ action = "set_size"; size = $chosenSz }
            })
            [void]$szGrid.Children.Add($sb)
        }
        [void]$script:MenuItemsPanel.Children.Add($szGrid)
    } elseif ($script:MenuTab -eq "learn") {
        # Tab 2: Toggle Bubble, 5s Recall Quiz, Quick Term Compass, Obsidian Sync All, Web Dashboard
        if ([int]$st.due_count -gt 0) {
            $dueLbl = if ($m.review_due) { [string]$m.review_due } else { ("Review Due ({0})" -f [int]$st.due_count) }
            [void]$script:MenuItemsPanel.Children.Add((New-MenuButtonRow $script:GlyphSpark $dueLbl $tokens $true {
                $script:MenuWin.Hide(); Emit-Json @{ action = "jump_due" }
            }))
        }
        [void]$script:MenuItemsPanel.Children.Add((New-MenuButtonRow $script:GlyphBubble ([string]$m.toggle) $tokens $false {
            $script:MenuWin.Hide(); Emit-Json @{ action = "toggle_bubble" }
        }))
        $quizMenuLbl = if ($m.mode_quiz) { [string]$m.mode_quiz } else { "5s Recall Quiz" }
        [void]$script:MenuItemsPanel.Children.Add((New-MenuButtonRow $script:GlyphQuiz $quizMenuLbl $tokens ($script:BubbleMode -eq "quiz") {
            $script:BubbleMode = "quiz"
            $script:QuizRevealed = $false
            $script:MenuWin.Hide()
            if (-not [bool]$script:State.bubble_open) { Emit-Json @{ action = "toggle_bubble" } }
            else { Apply-StateToUi $script:State }
        }))
        $compMenuLbl = if ($m.mode_compass) { [string]$m.mode_compass } else { "Quick Term Compass" }
        [void]$script:MenuItemsPanel.Children.Add((New-MenuButtonRow $script:GlyphCompass $compMenuLbl $tokens ($script:BubbleMode -eq "compass") {
            $script:BubbleMode = "compass"
            $script:MenuWin.Hide()
            if (-not [bool]$script:State.bubble_open) { Emit-Json @{ action = "toggle_bubble" } }
            else { Apply-StateToUi $script:State }
        }))
        Add-MenuSeparator $tokens
        [void]$script:MenuItemsPanel.Children.Add((New-MenuButtonRow $script:GlyphSync ([string]$m.sync_all) $tokens $false {
            $script:MenuWin.Hide(); Emit-Json @{ action = "sync_all" }
        }))
        [void]$script:MenuItemsPanel.Children.Add((New-MenuButtonRow $script:GlyphWeb ([string]$m.web) $tokens $false {
            $script:MenuWin.Hide(); Emit-Json @{ action = "open_web" }
        }))
        [void]$script:MenuItemsPanel.Children.Add((New-MenuButtonRow $script:GlyphFolder ([string]$m.open_sprites) $tokens $false {
            $script:MenuWin.Hide(); Emit-Json @{ action = "open_sprites" }
        }))
    } else {
        # Tab 3: Click-Through Lock, Edge Peek, Pause/Resume, Always-on-Top, 6-Language pills, Hide to Tray, Privacy, Quit
        $ctLbl = if ($m.click_through) { [string]$m.click_through } else { "Click-Through Lock" }
        [void]$script:MenuItemsPanel.Children.Add((New-MenuButtonRow $script:GlyphLock $ctLbl $tokens ([bool]$st.click_through) {
            $script:MenuWin.Hide(); Emit-Json @{ action = "toggle_click_through" }
        }))
        $epLbl = if ($m.edge_peek) { [string]$m.edge_peek } else { "Edge Peek (Right)" }
        [void]$script:MenuItemsPanel.Children.Add((New-MenuButtonRow $script:GlyphEdge $epLbl $tokens ([bool]$st.edge_peek) {
            $script:MenuWin.Hide(); Emit-Json @{ action = "toggle_edge_peek" }
        }))
        $pauseG = if ([bool]$st.paused) { $script:GlyphPlay } else { $script:GlyphPause }
        [void]$script:MenuItemsPanel.Children.Add((New-MenuButtonRow $pauseG ([string]$m.pause) $tokens ([bool]$st.paused) {
            $script:MenuWin.Hide(); Emit-Json @{ action = "toggle_pause" }
        }))
        [void]$script:MenuItemsPanel.Children.Add((New-MenuButtonRow $script:GlyphPin ([string]$m.topmost) $tokens ([bool]$st.topmost) {
            $script:MenuWin.Hide(); Emit-Json @{ action = "toggle_topmost" }
        }))

        Add-MenuSeparator $tokens

        $lHdr = New-Object System.Windows.Controls.TextBlock
        $lHdr.Text = [string]$m.lang
        $lHdr.FontFamily = $script:UiFont; $lHdr.FontSize = 10.5; $lHdr.FontWeight = [System.Windows.FontWeights]::SemiBold
        $lHdr.Foreground = $tokens.Muted; $lHdr.Margin = [System.Windows.Thickness]::new(8, 2, 8, 4)
        [void]$script:MenuItemsPanel.Children.Add($lHdr)

        $lWrap = New-Object System.Windows.Controls.WrapPanel
        $lWrap.Margin = [System.Windows.Thickness]::new(6, 0, 6, 4)
        foreach ($lgItem in $st.languages) {
            $lCode = [string]$lgItem.code
            $lLbl = [string]$lgItem.label
            $lBtn = New-Object System.Windows.Controls.Button
            $lBtn.Height = 23; $lBtn.Padding = [System.Windows.Thickness]::new(7, 0, 7, 0)
            $lBtn.Margin = [System.Windows.Thickness]::new(0, 0, 4, 4); $lBtn.BorderThickness = [System.Windows.Thickness]::new(1)
            $lBtn.Cursor = [System.Windows.Input.Cursors]::Hand; $lBtn.Focusable = $false
            $lTb = New-Object System.Windows.Controls.TextBlock
            $lTb.Text = $lLbl; $lTb.FontFamily = $script:UiFont; $lTb.FontSize = 10; $lTb.FontWeight = [System.Windows.FontWeights]::SemiBold
            $lBtn.Content = $lTb
            $isL = ($lCode -eq [string]$st.lang)
            Set-RoundedButtonTemplate $lBtn $(if ($isL) { $tokens.ActiveChipBg } else { $tokens.PillBg }) $(if ($isL) { $tokens.ActiveChipBg } else { $tokens.MenuBorder }) $(if ($isL) { $tokens.ActiveChipFg } else { $tokens.Ink }) $tokens.MenuHover 7
            $lBtn.Tag = $lCode
            $lBtn.Add_Click({
                param($sender, $e)
                $lc = [string]$sender.Tag
                $script:MenuWin.Hide()
                Emit-Json @{ action = "select_lang"; code = $lc }
            })
            [void]$lWrap.Children.Add($lBtn)
        }
        [void]$script:MenuItemsPanel.Children.Add($lWrap)

        Add-MenuSeparator $tokens

        $trayLabel = if ([bool]$st.visible) { [string]$m.hide_tray } else { [string]$m.show_sprite }
        [void]$script:MenuItemsPanel.Children.Add((New-MenuButtonRow $script:GlyphDown $trayLabel $tokens $false {
            $script:MenuWin.Hide(); Emit-Json @{ action = "toggle_visible" }
        }))

        $pRow = New-Object System.Windows.Controls.StackPanel
        $pRow.Orientation = [System.Windows.Controls.Orientation]::Horizontal
        $pRow.Margin = [System.Windows.Thickness]::new(8, 3, 8, 3)
        $pIc = New-Object System.Windows.Controls.TextBlock
        $pIc.Text = $script:GlyphShield; $pIc.FontFamily = $script:IconFont; $pIc.FontSize = 10.5
        $pIc.Foreground = $tokens.OkFg; $pIc.VerticalAlignment = [System.Windows.VerticalAlignment]::Center
        $pIc.Margin = [System.Windows.Thickness]::new(0, 0, 6, 0)
        $pTx = New-Object System.Windows.Controls.TextBlock
        $pTx.Text = [string]$m.privacy; $pTx.FontFamily = $script:UiFont; $pTx.FontSize = 10
        $pTx.Foreground = $tokens.Muted; $pTx.TextWrapping = [System.Windows.TextWrapping]::Wrap; $pTx.MaxWidth = 246
        [void]$pRow.Children.Add($pIc); [void]$pRow.Children.Add($pTx)
        [void]$script:MenuItemsPanel.Children.Add($pRow)

        [void]$script:MenuItemsPanel.Children.Add((New-MenuButtonRow $script:GlyphQuit ([string]$m.quit) $tokens $false {
            $script:MenuWin.Hide(); Emit-Json @{ action = "quit" }
        }))
    }
}

function Show-PopoverMenuAt([double]$screenX, [double]$screenY) {
    if ($null -eq $script:State) { return }
    $script:MenuSpritesExpanded = $false
    Build-MenuContents
    $script:MenuWin.UpdateLayout()
    $mw = if ($script:MenuWin.ActualWidth -gt 40) { $script:MenuWin.ActualWidth } else { 316.0 }
    $mh = if ($script:MenuWin.ActualHeight -gt 40) { $script:MenuWin.ActualHeight } else { 340.0 }
    $vs = Get-VirtualScreenRect
    $mx = [Math]::Max($vs.Left + 4, [Math]::Min($vs.Right - $mw - 4, $screenX - $mw + 24))
    $my = [Math]::Max($vs.Top + 4, [Math]::Min($vs.Bottom - $mh - 42, $screenY - $mh + 20))
    $script:MenuWin.Left = $mx
    $script:MenuWin.Top = $my
    $script:MenuWin.Show()
    [void]$script:MenuWin.Activate()
}

function Render-ElementToPng([System.Windows.FrameworkElement]$el, [string]$outPath) {
    if (-not $outPath) { return }
    $parentDir = [System.IO.Path]::GetDirectoryName($outPath)
    if ($parentDir -and -not (Test-Path -LiteralPath $parentDir)) {
        New-Item -ItemType Directory -Path $parentDir -Force | Out-Null
    }
    $el.UpdateLayout()
    $w = [int][Math]::Ceiling([Math]::Max(1.0, $el.ActualWidth))
    $h = [int][Math]::Ceiling([Math]::Max(1.0, $el.ActualHeight))
    $rtb = New-Object System.Windows.Media.Imaging.RenderTargetBitmap($w, $h, 96, 96, [System.Windows.Media.PixelFormats]::Pbgra32)
    $rtb.Render($el)
    $enc = New-Object System.Windows.Media.Imaging.PngBitmapEncoder
    $enc.Frames.Add([System.Windows.Media.Imaging.BitmapFrame]::Create($rtb))
    $fs = [System.IO.File]::Open($outPath, [System.IO.FileMode]::Create, [System.IO.FileAccess]::Write)
    try {
        $enc.Save($fs)
    } finally {
        $fs.Dispose()
    }
}

# ---------------- Mouse, Drag, Keyboard Shortcuts & Tray Handlers ----------------
function Send-SrsReview([string]$quality) {
    $script:QuizRevealed = $false
    Emit-Json @{ action = "srs_review"; quality = $quality }
}
$script:IsDraggingSprite = $false
$script:DragMoved = $false
$script:DragMouseStart = [System.Drawing.Point]::new(0, 0)
$script:DragWinStartX = 0.0
$script:DragWinStartY = 0.0
$script:LastDragX = 0

$script:SpriteRoot.Add_MouseEnter({
    $script:SpriteHovered = $true
    if ($null -ne $script:State) {
        if ([int]$script:State.total_entries -gt 0) {
            $script:ProgressPill.Visibility = [System.Windows.Visibility]::Visible
        }
        if ([bool]$script:State.edge_peek) {
            Update-SpritePositionForEdgePeek $script:State
        }
    }
})

$script:SpriteRoot.Add_MouseLeave({
    $script:SpriteHovered = $false
    $script:ProgressPill.Visibility = [System.Windows.Visibility]::Collapsed
    if ($null -ne $script:State -and [bool]$script:State.edge_peek -and -not $script:IsDraggingSprite) {
        Update-SpritePositionForEdgePeek $script:State
    }
})

$script:SpriteRoot.Add_MouseLeftButtonDown({
    param($s, $e)
    $script:IsDraggingSprite = $true
    $script:DragMoved = $false
    $script:DragMouseStart = [System.Windows.Forms.Control]::MousePosition
    $script:LastDragX = $script:DragMouseStart.X
    $script:DragWinStartX = $script:SpriteWin.Left
    $script:DragWinStartY = $script:SpriteWin.Top
    [void]$script:SpriteRoot.CaptureMouse()
})

$script:SpriteRoot.Add_MouseMove({
    param($s, $e)
    if (-not $script:IsDraggingSprite) { return }
    $cur = [System.Windows.Forms.Control]::MousePosition
    $dx = $cur.X - $script:DragMouseStart.X
    $dy = $cur.Y - $script:DragMouseStart.Y
    $vx = $cur.X - $script:LastDragX
    $script:LastDragX = $cur.X
    if ([Math]::Abs($dx) -gt 4 -or [Math]::Abs($dy) -gt 4) {
        $script:DragMoved = $true
    }
    if ($script:DragMoved) {
        $vs = Get-VirtualScreenRect
        $sz = $script:CurrentSpriteWinSize
        $nx = [Math]::Max($vs.Left, [Math]::Min($vs.Right - $sz, $script:DragWinStartX + $dx))
        $ny = [Math]::Max($vs.Top, [Math]::Min($vs.Bottom - $sz, $script:DragWinStartY + $dy))
        $script:SpriteWin.Left = $nx
        $script:SpriteWin.Top = $ny
        $tilt = [Math]::Max(-10.0, [Math]::Min(10.0, $vx * 0.65))
        $script:SpriteRotate.Angle = $tilt
        if ($script:BubbleWin.Visibility -eq [System.Windows.Visibility]::Visible) {
            Reposition-BubbleWindow
        }
    }
})

$script:SpriteRoot.Add_MouseLeftButtonUp({
    param($s, $e)
    if (-not $script:IsDraggingSprite) { return }
    $script:IsDraggingSprite = $false
    $script:SpriteRoot.ReleaseMouseCapture()
    # Relax tilt smoothly back to 0 degrees
    $relax = New-Object System.Windows.Media.Animation.DoubleAnimation($script:SpriteRotate.Angle, 0.0, [System.Windows.Duration]::new([TimeSpan]::FromMilliseconds(180)))
    $script:SpriteRotate.BeginAnimation([System.Windows.Media.RotateTransform]::AngleProperty, $relax)
    if ($script:DragMoved) {
        Emit-Json @{ action = "move"; x = [int][Math]::Round($script:SpriteWin.Left); y = [int][Math]::Round($script:SpriteWin.Top) }
    } else {
        $pt = $e.GetPosition($script:SpriteRoot)
        if ($null -ne $script:State -and [bool]$script:State.bubble_open -and $pt.Y -lt ($script:CurrentSpriteWinSize * 0.36)) {
            Play-CelebrationHop $true
            Emit-Json @{ action = "pet_head" }
        } else {
            Emit-Json @{ action = "toggle_bubble" }
        }
    }
})

$script:SpriteRoot.Add_MouseRightButtonUp({
    param($s, $e)
    $pt = [System.Windows.Forms.Control]::MousePosition
    Show-PopoverMenuAt $pt.X $pt.Y
})

$script:BubbleCard.Add_MouseRightButtonUp({
    param($s, $e)
    $pt = [System.Windows.Forms.Control]::MousePosition
    Show-PopoverMenuAt $pt.X $pt.Y
})

$script:BubbleWin.Add_MouseEnter({ Emit-Json @{ action = "hover"; hovered = $true } })
$script:BubbleWin.Add_MouseLeave({ Emit-Json @{ action = "hover"; hovered = $false } })

# Window-local PreviewKeyDown shortcuts (0 global hooks!)
$script:BubbleWin.Add_PreviewKeyDown({
    param($s, $e)
    $k = $e.Key
    if ($k -eq [System.Windows.Input.Key]::Escape) {
        $e.Handled = $true
        Emit-Json @{ action = "close_bubble" }
    } elseif ($k -eq [System.Windows.Input.Key]::Left) {
        $e.Handled = $true
        Emit-Json @{ action = "prev_entry" }
    } elseif ($k -eq [System.Windows.Input.Key]::Right) {
        $e.Handled = $true
        Emit-Json @{ action = "next_entry" }
    } elseif ($k -eq [System.Windows.Input.Key]::Space -or $k -eq [System.Windows.Input.Key]::F) {
        if ($script:BubbleMode -eq "quiz") {
            $e.Handled = $true
            $script:QuizRevealed = -not $script:QuizRevealed
            if ($null -ne $script:State) { Apply-BubbleModeVisibility $script:State (Get-ThemeTokens ([string]$script:State.theme)) }
        } elseif ($k -eq [System.Windows.Input.Key]::Space) {
            $e.Handled = $true
            $script:BubbleMode = "quiz"
            $script:QuizRevealed = $false
            if ($null -ne $script:State) { Apply-BubbleModeVisibility $script:State (Get-ThemeTokens ([string]$script:State.theme)) }
        }
    } elseif ($k -eq [System.Windows.Input.Key]::C) {
        if ($script:State -and $script:State.prompt_raw) {
            try { [System.Windows.Clipboard]::SetText([string]$script:State.prompt_raw) } catch {}
        }
        $e.Handled = $true
        Emit-Json @{ action = "copy" }
    } elseif ($k -eq [System.Windows.Input.Key]::M) {
        $e.Handled = $true
        Emit-Json @{ action = "toggle_mastered" }
    } elseif ($script:BubbleMode -eq "quiz" -and $script:QuizRevealed -and ($k -eq [System.Windows.Input.Key]::D1 -or $k -eq [System.Windows.Input.Key]::NumPad1)) {
        $e.Handled = $true
        Send-SrsReview "again"
    } elseif ($script:BubbleMode -eq "quiz" -and $script:QuizRevealed -and ($k -eq [System.Windows.Input.Key]::D2 -or $k -eq [System.Windows.Input.Key]::NumPad2)) {
        $e.Handled = $true
        Send-SrsReview "good"
    } elseif ($script:BubbleMode -eq "quiz" -and $script:QuizRevealed -and ($k -eq [System.Windows.Input.Key]::D3 -or $k -eq [System.Windows.Input.Key]::NumPad3)) {
        $e.Handled = $true
        Send-SrsReview "easy"
    }
})

$script:BtnPin.Add_Click({ Emit-Json @{ action = "toggle_pin" } })
$script:BtnPause.Add_Click({ Emit-Json @{ action = "toggle_pause" } })
$script:BtnPrev.Add_Click({ Emit-Json @{ action = "prev_entry" } })
$script:BtnNext.Add_Click({ Emit-Json @{ action = "next_entry" } })
$script:BtnClose.Add_Click({ Emit-Json @{ action = "close_bubble" } })
$script:TabModeCoach.Add_Click({
    $script:BubbleMode = "coach"
    if ($null -ne $script:State) { Apply-StateToUi $script:State }
})
$script:TabModeQuiz.Add_Click({
    $script:BubbleMode = "quiz"
    $script:QuizRevealed = $false
    if ($null -ne $script:State) { Apply-StateToUi $script:State }
})
$script:TabModeCompass.Add_Click({
    $script:BubbleMode = "compass"
    if ($null -ne $script:State) { Apply-StateToUi $script:State }
})
$script:SpokenText.Add_MouseLeftButtonUp({ Emit-Json @{ action = "toggle_quote" } })
$script:ToggleOrigText.Add_MouseLeftButtonUp({ param($s, $e) $e.Handled = $true; Emit-Json @{ action = "toggle_orig" } })
$script:BtnCopy.Add_Click({
    if ($script:State -and $script:State.prompt_raw) {
        try { [System.Windows.Clipboard]::SetText([string]$script:State.prompt_raw) } catch {}
    }
    Emit-Json @{ action = "copy" }
})
$script:BtnMaster.Add_Click({ Emit-Json @{ action = "toggle_mastered" } })
$script:BtnObsidian.Add_Click({ Emit-Json @{ action = "obsidian" } })
$script:BtnWeb.Add_Click({ Emit-Json @{ action = "open_web" } })
$script:BtnSyncAllEmpty.Add_Click({ Emit-Json @{ action = "sync_all" } })
$script:BtnWebEmpty.Add_Click({ Emit-Json @{ action = "open_web" } })
$script:BtnQuizReveal.Add_Click({
    $script:QuizRevealed = $true
    if ($null -ne $script:State) { Apply-BubbleModeVisibility $script:State (Get-ThemeTokens ([string]$script:State.theme)) }
})
$script:BtnQuizAgain.Add_Click({ Send-SrsReview "again" })
$script:BtnQuizGood.Add_Click({ Send-SrsReview "good" })
$script:BtnQuizEasy.Add_Click({ Send-SrsReview "easy" })

$script:MenuWin.Add_Deactivated({
    if (-not $script:SuppressMenuDeactivate) {
        $script:MenuWin.Hide()
    }
})
$script:MenuWin.Add_PreviewKeyDown({
    param($s, $e)
    if ($e.Key -eq [System.Windows.Input.Key]::Escape) {
        $script:MenuWin.Hide()
    }
})

$script:NotifyIcon.add_MouseUp({
    param($s, $e)
    if ($e.Button -eq [System.Windows.Forms.MouseButtons]::Left) {
        if ($null -ne $script:State -and [bool]$script:State.click_through) {
            Emit-Json @{ action = "toggle_click_through" }
        } else {
            Emit-Json @{ action = "toggle_visible" }
        }
    } elseif ($e.Button -eq [System.Windows.Forms.MouseButtons]::Right) {
        $pt = [System.Windows.Forms.Control]::MousePosition
        $script:SpriteWin.Dispatcher.BeginInvoke([Action]{
            Show-PopoverMenuAt $pt.X $pt.Y
        }) | Out-Null
    }
})

function Shutdown-Companion() {
    try { if ($null -ne $script:PollTimer) { $script:PollTimer.Stop() } } catch {}
    try {
        if ($null -ne $script:NotifyIcon) {
            $script:NotifyIcon.Visible = $false
            $script:NotifyIcon.Dispose()
        }
    } catch {}
    try { $script:MenuWin.Close() } catch {}
    try { $script:BubbleWin.Close() } catch {}
    try { $script:SpriteWin.Close() } catch {}
    try { $script:App.Shutdown() } catch {}
}

function Handle-CommandLine([string]$line) {
    try {
        $msg = $line | ConvertFrom-Json
    } catch {
        return
    }
    if ($null -eq $msg) { return }
    $kind = [string]$msg.type
    if ($kind -eq "state") {
        Apply-StateToUi $msg
    } elseif ($kind -eq "quit") {
        Shutdown-Companion
    } elseif ($kind -eq "capture") {
        try {
            $origTheme = if ($null -ne $script:State) { [string]$script:State.theme } else { "storybook-day" }
            $origMode = $script:BubbleMode
            $origTab = $script:MenuTab
            if ($msg.mode) { $script:BubbleMode = [string]$msg.mode }
            $origReveal = $script:QuizRevealed
            if ($null -ne $msg.reveal) { $script:QuizRevealed = [bool]$msg.reveal }
            if ($msg.menu_tab) { $script:MenuTab = [string]$msg.menu_tab }
            if ($msg.theme -and $null -ne $script:State) {
                $script:State.theme = [string]$msg.theme
                $script:State.visible = $true
                $script:State.bubble_open = $true
                Apply-StateToUi $script:State
            }
            $script:SuppressMenuDeactivate = $true
            $script:SpriteWin.Show()
            $script:BubbleWin.Show()
            $script:MenuWin.Show()
            Build-MenuContents
            $script:App.Dispatcher.Invoke([Action]{}, [System.Windows.Threading.DispatcherPriority]::ContextIdle)
            $script:SpriteWin.UpdateLayout()
            $script:BubbleWin.UpdateLayout()
            $script:MenuWin.UpdateLayout()
            $script:BubbleCard.BeginAnimation([System.Windows.UIElement]::OpacityProperty, $null)
            $script:BubbleCard.Opacity = 1.0
            if ($msg.bubble_path) {
                Render-ElementToPng $script:BubbleRoot ([string]$msg.bubble_path)
            }
            if ($msg.menu_path) {
                Render-ElementToPng $script:MenuRoot ([string]$msg.menu_path)
            }
            if ($msg.sprite_path) {
                Render-ElementToPng $script:SpriteRoot ([string]$msg.sprite_path)
            }
            $script:MenuWin.Hide()
            $script:SuppressMenuDeactivate = $false
            $script:BubbleMode = $origMode
            $script:QuizRevealed = $origReveal
            $script:MenuTab = $origTab
            if ($null -ne $script:State -and $msg.theme) {
                $script:State.theme = $origTheme
                Apply-StateToUi $script:State
            }
            $hasSrc = ($null -ne $script:SpriteImage.Source)
            Emit-Json @{ action = "captured"; ok = $true; sprite_loaded = $hasSrc }
        } catch {
            $script:SuppressMenuDeactivate = $false
            Emit-Json @{ action = "captured"; ok = $false; error = [string]$_.Exception.Message }
        }
    }
}

[StlStdinPump]::Start()
$script:PollTimer = New-Object System.Windows.Threading.DispatcherTimer
$script:PollTimer.Interval = [TimeSpan]::FromMilliseconds(35)
$script:PollTimer.Add_Tick({
    $batch = 0
    $line = $null
    while ($batch -lt 12 -and [StlStdinPump]::Lines.TryDequeue([ref]$line)) {
        $batch++
        $trimmed = if ($null -ne $line) { $line.Trim() } else { "" }
        if ($trimmed) {
            Handle-CommandLine $trimmed
        }
    }
    if ([StlStdinPump]::Closed -and [StlStdinPump]::Lines.IsEmpty) {
        Shutdown-Companion
    }
})
$script:PollTimer.Start()

Emit-Json @{ ready = $true }
[void]$script:App.Run()
