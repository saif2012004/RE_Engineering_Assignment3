# Graph Visualizations for Apache Commons IO Analysis

This document provides textual representations and descriptions of various dependency and relationship graphs for the selected classes in Apache Commons IO.

---

## 1. IOUtils Class Graphs

### Location: `org/apache/commons/io/IOUtils.java`

### 1.1 Butterfly Graph

```
                    Incoming Dependencies (Called By)
                            ↓ ↓ ↓ ↓ ↓

FileUtils ────────┐
PathUtils ────────┤
FileChannels ─────┤
Build Classes ────┤
Input Streams ────┤
Output Streams ───┤         ┌──────────────────┐
Monitor Classes ──┤────────→│     IOUtils      │
File Visitors ────┤         │                  │
Serialization ────┤         │  186 methods     │
Comparators ──────┤         │  11 inner classes│
FilesUncheck ─────┤         └──────────────────┘
40+ other ────────┘                  │
classes                              ↓ ↓ ↓ ↓ ↓

                    Outgoing Dependencies (Calls)

                    InputStream ────────┐
                    OutputStream ───────┤
                    Reader ─────────────┤
                    Writer ─────────────┤
                    ByteBuffer ─────────┤
                    Charset ────────────┤
                    FileChannel ────────┤
                    Charsets ───────────┤
                    Function.* ─────────┤
                    ByteArray* ─────────┘
```

**Analysis**: IOUtils is a hub class with very high fan-in (40+ classes depend on it) and moderate fan-out (depends on 10+ classes).

### 1.2 Call Graph (Key Methods)

```
IOUtils
  │
  ├─ copy(InputStream, OutputStream) : long
  │   ├─→ copyLarge(InputStream, OutputStream, byte[])
  │   │    └─→ read(InputStream, byte[])
  │   └─→ write(OutputStream, byte[])
  │
  ├─ toByteArray(InputStream) : byte[]
  │   ├─→ ByteArrayOutputStream.<init>()
  │   ├─→ copy(InputStream, OutputStream)
  │   └─→ ByteArrayOutputStream.toByteArray()
  │
  ├─ toString(InputStream, Charset) : String
  │   ├─→ toByteArray(InputStream)
  │   └─→ new String(byte[], Charset)
  │
  ├─ readFully(InputStream, byte[])
  │   └─→ read(InputStream, byte[], int, int)
  │        └─→ InputStream.read()
  │
  ├─ write(byte[], OutputStream)
  │   └─→ OutputStream.write(byte[], int, int)
  │
  └─ closeQuietly(Closeable)
      └─→ Closeable.close() [with exception handling]
```

### 1.3 Call-By Graph (Who Calls IOUtils)

```
                     IOUtils Methods Called By:

    ┌──────────────────────────────────────────────┐
    │          FileUtils                           │
    │  ├─ copyFile() → IOUtils.copy()              │
    │  ├─ readFileToByteArray() → IOUtils.toByteArray() │
    │  └─ writeStringToFile() → IOUtils.write()    │
    └──────────────────────────────────────────────┘
                            ↓
    ┌──────────────────────────────────────────────┐
    │          PathUtils                           │
    │  ├─ readBytes() → IOUtils.toByteArray()      │
    │  └─ copy() → IOUtils.copy()                  │
    └──────────────────────────────────────────────┘
                            ↓
    ┌──────────────────────────────────────────────┐
    │     Input Stream Classes                     │
    │  ├─ BoundedInputStream → IOUtils.skip()      │
    │  ├─ ProxyInputStream → IOUtils.closeQuietly()│
    │  └─ TeeInputStream → IOUtils.copy()          │
    └──────────────────────────────────────────────┘
                            ↓
    ┌──────────────────────────────────────────────┐
    │    Output Stream Classes                     │
    │  ├─ ProxyOutputStream → IOUtils.closeQuietly()│
    │  ├─ TeeOutputStream → IOUtils.copy()         │
    │  └─ DeferredFileOutputStream → IOUtils.copy()│
    └──────────────────────────────────────────────┘
                            ↓
    ┌──────────────────────────────────────────────┐
    │       Build Package                          │
    │  └─ AbstractStreamBuilder → IOUtils methods  │
    └──────────────────────────────────────────────┘
```

### 1.4 File Dependency Graph

```
                  java.io.*
                     ↑
                     │
    ┌────────────────┴────────────────┐
    │                                 │
Charsets.java                   Function.*
    ↑                                 ↑
    │                                 │
    └────────────┬────────────────────┘
                 │
                 │
         ┌───────────────┐
         │  IOUtils.java │
         └───────────────┘
                 │
                 │
    ┬────────────┴────────────────────────────────┬
    │            │            │                   │
FileUtils.java PathUtils  Input/*           Output/*
    │            │            │                   │
    │            │            │                   │
Comparator/*  File/*     Monitor/*          Serialization/*
```

**Observation**: IOUtils is a central dependency with very high coupling.

### 1.5 UML Class Diagram

```plantuml
┌────────────────────────────────────────────────┐
│           <<utility>>                          │
│              IOUtils                           │
├────────────────────────────────────────────────┤
│ - EMPTY_BYTE_ARRAY: byte[]                     │
│ - DEFAULT_BUFFER_SIZE: int = 8192             │
│ - SKIP_BUFFER_SIZE: int = 2048                │
│ - SCRATCH_BYTE_BUFFER_RW: byte[]              │
│ - SCRATCH_CHAR_BUFFER_RW: char[]              │
├────────────────────────────────────────────────┤
│ + buffer(InputStream): BufferedInputStream     │
│ + buffer(OutputStream): BufferedOutputStream   │
│ + buffer(Reader): BufferedReader               │
│ + buffer(Writer): BufferedWriter               │
│ + closeQuietly(Closeable): void (10 overloads) │
│ + consume(InputStream): long                   │
│ + contentEquals(InputStream, InputStream): boolean │
│ + copy(InputStream, OutputStream): int         │
│ + copy(InputStream, Writer): void              │
│ + copy(Reader, OutputStream): void             │
│ + copy(Reader, Writer): int                    │
│ + copyLarge(InputStream, OutputStream): long   │
│ + copyLarge(Reader, Writer): long              │
│ + lineIterator(InputStream, Charset): LineIterator │
│ + read(InputStream, byte[]): int               │
│ + readFully(InputStream, byte[]): void         │
│ + readFully(Reader, char[]): void              │
│ + readLines(InputStream): List<String>         │
│ + resourceToByteArray(String): byte[]          │
│ + resourceToString(String, Charset): String    │
│ + skip(InputStream, long): long                │
│ + skipFully(InputStream, long): void           │
│ + toByteArray(InputStream): byte[] (8 overloads) │
│ + toCharArray(InputStream, Charset): char[]    │
│ + toInputStream(CharSequence, Charset): InputStream │
│ + toString(InputStream, Charset): String (10 overloads) │
│ + write(byte[], OutputStream): void (20 overloads) │
└────────────────────────────────────────────────┘
```

---

## 2. FileUtils Class Graphs

### Location: `org/apache/commons/io/FileUtils.java`

### 2.1 Butterfly Graph

```
              Incoming Dependencies
                      ↓
    PathUtils ────────┐
    Monitor/* ────────┤
    Comparator/* ─────┤
    FilesUncheck ─────┤
    Test Classes ─────┤      ┌──────────────────┐
    External Apps ────┤─────→│   FileUtils      │
    Build Classes ────┘      │                  │
                             │  160 methods     │
                             │  2 classes       │
                             └──────────────────┘
                                     │
                                     ↓
                        Outgoing Dependencies

                        IOUtils ──────────┐
                        FilenameUtils ────┤
                        File ─────────────┤
                        Path ─────────────┤
                        FileFilter/* ─────┤
                        FileVisitor ──────┤
                        Charsets ─────────┘
```

### 2.2 Call Graph (Key Methods)

```
FileUtils
  │
  ├─ copyFile(File, File)
  │   ├─→ openInputStream(File) : FileInputStream
  │   ├─→ openOutputStream(File) : FileOutputStream
  │   └─→ IOUtils.copy(InputStream, OutputStream)
  │
  ├─ copyDirectory(File, File)
  │   ├─→ listFiles(File) : Collection<File>
  │   ├─→ forceMkdir(File)
  │   └─→ copyFile(File, File) [recursive]
  │
  ├─ deleteDirectory(File)
  │   ├─→ listFiles(File)
  │   ├─→ forceDelete(File) [recursive]
  │   └─→ delete(File)
  │
  ├─ readFileToString(File, Charset) : String
  │   ├─→ openInputStream(File)
  │   ├─→ IOUtils.toString(InputStream, Charset)
  │   └─→ IOUtils.closeQuietly(InputStream)
  │
  ├─ writeStringToFile(File, String, Charset)
  │   ├─→ openOutputStream(File, boolean)
  │   ├─→ IOUtils.write(String, OutputStream, Charset)
  │   └─→ IOUtils.closeQuietly(OutputStream)
  │
  └─ listFiles(File, String[], boolean) : Collection<File>
      ├─→ directoryContains(File, File)
      ├─→ FileFilterUtils.suffixFileFilter()
      └─→ FileFilterUtils.andFileFilter()
```

### 2.3 UML Class Diagram

```
┌─────────────────────────────────────────────┐
│          <<utility>>                        │
│           FileUtils                         │
├─────────────────────────────────────────────┤
│ + copyDirectory(File, File): void (8)       │
│ + copyFile(File, File): void (10)           │
│ + copyFileToDirectory(File, File): void     │
│ + copyInputStreamToFile(InputStream, File)  │
│ + copyURLToFile(URL, File): void            │
│ + deleteDirectory(File): void               │
│ + deleteQuietly(File): boolean              │
│ + directoryContains(File, File): boolean    │
│ + forceDelete(File): void                   │
│ + forceMkdir(File): void                    │
│ + forceMkdirParent(File): void              │
│ + getFile(File, String...): File            │
│ + getTempDirectory(): File                  │
│ + getUserDirectory(): File                  │
│ + isFileNewer(File, Date): boolean          │
│ + isFileOlder(File, Date): boolean          │
│ + iterateFiles(File, String[], boolean): Iterator │
│ + lineIterator(File, String): LineIterator │
│ + listFiles(File, String[], boolean): Collection │
│ + moveDirectory(File, File): void           │
│ + moveFile(File, File): void                │
│ + moveFileToDirectory(File, File, boolean)  │
│ + openInputStream(File): FileInputStream    │
│ + openOutputStream(File): FileOutputStream  │
│ + readFileToByteArray(File): byte[]         │
│ + readFileToString(File, Charset): String (6) │
│ + readLines(File, Charset): List<String> (4) │
│ + sizeOf(File): long                        │
│ + sizeOfDirectory(File): long               │
│ + touch(File): void                         │
│ + write(File, CharSequence, Charset): void (8) │
│ + writeByteArrayToFile(File, byte[]): void  │
│ + writeLines(File, Collection): void        │
│ + writeStringToFile(File, String, Charset): void │
└─────────────────────────────────────────────┘
          │
          │ uses
          ▼
┌─────────────────────────────────────────────┐
│         <<interface>>                       │
│         FileFilter                          │
├─────────────────────────────────────────────┤
│ + accept(File): boolean                     │
└─────────────────────────────────────────────┘
```

---

## 3. PathUtils Class Graphs

### Location: `org/apache/commons/io/file/PathUtils.java`

### 3.1 Butterfly Graph

```
            Incoming Dependencies
                    ↓
File Operations ────┐
DeletingPathVisitor ┤
CountingPathVisitor ┤    ┌──────────────────┐
AccumulatorPathVisitor   │   PathUtils      │
FilesUncheck ───────┤───→│                  │
Test Classes ───────┘    │  115 methods     │
                         │  2 classes       │
                         └──────────────────┘
                                 │
                                 ↓
                    Outgoing Dependencies

                    Files ────────────┐
                    Path ─────────────┤
                    FileVisitor ──────┤
                    PathMatcher ──────┤
                    FileUtils ────────┤
                    FilenameUtils ────┤
                    IOUtils ──────────┤
                    Streams ──────────┘
```

### 3.2 Call Graph (NIO.2 Methods)

```
PathUtils
  │
  ├─ delete(Path, DeleteOption...)
  │   ├─→ Files.delete(Path)
  │   ├─→ Files.deleteIfExists(Path)
  │   └─→ Files.walkFileTree(Path, FileVisitor)
  │
  ├─ copyDirectory(Path, Path, CopyOption...)
  │   ├─→ Files.walkFileTree(Path, FileVisitor)
  │   ├─→ Files.createDirectories(Path)
  │   └─→ Files.copy(Path, Path, CopyOption[])
  │
  ├─ readString(Path, Charset) : String
  │   └─→ Files.readString(Path, Charset)
  │
  ├─ writeString(Path, CharSequence, Charset)
  │   └─→ Files.writeString(Path, CharSequence, Charset)
  │
  ├─ current() : Path
  │   └─→ Paths.get("")
  │
  └─ visitFileTree(Path, PathVisitor)
      └─→ Files.walkFileTree(Path, FileVisitor)
```

### 3.3 UML Class Diagram

```
┌──────────────────────────────────────────────┐
│           <<utility>>                        │
│            PathUtils                         │
├──────────────────────────────────────────────┤
│ + cleanDirectory(Path): Counters             │
│ + copyDirectory(Path, Path, CopyOption...)   │
│ + copyFile(Path, Path, CopyOption...): long  │
│ + copyFileToDirectory(Path, Path)            │
│ + count(Path): Counters                      │
│ + createParentDirectories(Path): Path        │
│ + current(): Path                            │
│ + delete(Path, DeleteOption...): Counters    │
│ + deleteDirectory(Path): Counters            │
│ + deleteFile(Path): Counters                 │
│ + directoryAndFileContentEquals(Path, Path): boolean │
│ + directoryContentEquals(Path, Path): boolean│
│ + fileContentEquals(Path, Path): boolean     │
│ + filter(PathMatcher, Path...): Path[]       │
│ + getAclEntryList(Path): List<AclEntry>      │
│ + getFileName(Path, Function): R             │
│ + getTempDirectory(): Path                   │
│ + isDirectory(Path, LinkOption...): boolean  │
│ + isEmpty(Path): boolean                     │
│ + isEmptyDirectory(Path): boolean            │
│ + isEmptyFile(Path): boolean                 │
│ + isNewer(Path, Instant): boolean            │
│ + isOlder(Path, Instant): boolean            │
│ + newDirectoryStream(Path, PathFilter)       │
│ + newInputStream(Path, OpenOption...): InputStream │
│ + newOutputStream(Path, boolean): OutputStream │
│ + readString(Path, Charset): String          │
│ + setReadOnly(Path, boolean): Path           │
│ + sizeOf(Path): long                         │
│ + sizeOfAsBigInteger(Path): BigInteger       │
│ + sizeOfDirectory(Path): long                │
│ + touch(Path): Path                          │
│ + visitFileTree(Path, PathVisitor): Counters │
│ + waitFor(Path, Duration): boolean           │
│ + walk(Path, PathFilter): Stream<Path>       │
│ + writeString(Path, CharSequence, Charset)   │
└──────────────────────────────────────────────┘
           │
           │ uses
           ▼
┌──────────────────────────────────────────────┐
│      <<interface>> PathVisitor               │
├──────────────────────────────────────────────┤
│ + visitFile(Path, BasicFileAttributes)       │
│ + visitFileFailed(Path, IOException)         │
│ + postVisitDirectory(Path, IOException)      │
│ + preVisitDirectory(Path, BasicFileAttributes)│
└──────────────────────────────────────────────┘
```

---

## 4. FilenameUtils Class Graphs

### Location: `org/apache/commons/io/FilenameUtils.java`

### 4.1 Butterfly Graph

```
         Incoming Dependencies
                 ↓
FileUtils ───────┐
Comparators ─────┤
PathUtils ───────┤      ┌──────────────────┐
FileFilters ─────┤─────→│ FilenameUtils    │
Serialization ───┤      │                  │
Test Classes ────┘      │  55 methods      │
                        │  8 classes       │
                        └──────────────────┘
                                │
                                ↓
                   Outgoing Dependencies

                   IOCase ──────────┐
                   String ──────────┤
                   File ────────────┤
                   Collection ──────┘
                   (Minimal dependencies)
```

### 4.2 Call Graph (Path Manipulation)

```
FilenameUtils
  │
  ├─ normalize(String) : String
  │   └─→ doNormalize(String, char, boolean) [COMPLEX]
  │        ├─→ requireNonNullChars(String)
  │        ├─→ getPrefixLength(String)
  │        └─→ flipSeparator(char)
  │
  ├─ concat(String, String) : String
  │   ├─→ getPrefixLength(String)
  │   └─→ normalize(String)
  │
  ├─ separatorsToUnix(String) : String
  │   └─→ replace(String, char, char)
  │
  ├─ separatorsToWindows(String) : String
  │   └─→ replace(String, char, char)
  │
  ├─ getPrefix(String) : String
  │   ├─→ getPrefixLength(String)
  │   └─→ substring(String, int, int)
  │
  ├─ getPath(String) : String
  │   ├─→ getPrefixLength(String)
  │   └─→ indexOfLastSeparator(String)
  │
  ├─ getName(String) : String
  │   └─→ indexOfLastSeparator(String)
  │
  ├─ getBaseName(String) : String
  │   ├─→ getName(String)
  │   └─→ indexOfExtension(String)
  │
  ├─ getExtension(String) : String
  │   ├─→ indexOfExtension(String)
  │   └─→ substring(String, int)
  │
  └─ wildcardMatch(String, String) : boolean [COMPLEX]
      ├─→ wildcardMatchOnSystem(String, String)
      └─→ IOCase.SENSITIVE.checkCompareTo()
```

### 4.3 Complexity Hotspot Visualization

```
FilenameUtils Methods by Complexity:

[▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓] doNormalize (30)
[▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓]       isIPv6Address (25)
[▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓]         getPrefixLength (23)
[▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓]             wildcardMatch (18)
[▓▓▓▓▓▓▓]                        directoryContains (7)
[▓▓▓▓]                           concat (4)
[▓▓]                             normalize (2)
[▓]                              getName, getExtension (1)

Legend: Each ▓ = 1 complexity point
```

---

## 5. Tailer Class Graphs

### Location: `org/apache/commons/io/input/Tailer.java`

### 5.1 Class Structure Diagram

```
┌──────────────────────────────────────┐
│   Tailer implements Runnable,        │
│          Closeable                   │
├──────────────────────────────────────┤
│ - listener: TailerListener           │◄─────┐
│ - file: File                         │      │
│ - charset: Charset                   │      │ composition
│ - delayMillis: long                  │      │
│ - endOfFileReached: boolean          │      │
│ - reOpen: boolean                    │      │
│ - reader: RandomAccessResourceBridge │      │
├──────────────────────────────────────┤      │
│ + run(): void                        │      │
│ + stop(): void                       │      │
│ + close(): void                      │      │
│ - readLines(RandomAccessResourceBridge): long │
│ - getRemainingLines(reader): List<String> │
└──────────────────────────────────────┘      │
                                              │
                                              │
┌──────────────────────────────────────┐      │
│   <<interface>> TailerListener       │◄─────┘
├──────────────────────────────────────┤
│ + handle(line: String): void         │
│ + handleException(ex: Exception): void
│ + fileNotFound(): void               │
│ + fileRotated(): void                │
│ + init(tailer: Tailer): void         │
└──────────────────────────────────────┘
         △
         │ implements
         │
┌────────┴──────────────────────────────┐
│   TailerListenerAdapter               │
├───────────────────────────────────────┤
│ + handle(line: String): void          │
│ + handleException(ex: Exception): void│
└───────────────────────────────────────┘
```

### 5.2 Sequence Diagram (File Tailing)

```
User          Tailer         File          TailerListener
 │              │             │                   │
 │─new Tailer()→│             │                   │
 │              │─init()─────→│                   │
 │              │             │                   │
 │─start()─────→│             │                   │
 │              │─run()       │                   │
 │              │  │          │                   │
 │              │  │──exists?→│                   │
 │              │  │          │                   │
 │              │  │◄─yes─────│                   │
 │              │  │          │                   │
 │              │  │─open()──→│                   │
 │              │  │          │                   │
 │              │  ╞══════════╧═══════════════════╡
 │              │  ║  Loop [while running]        ║
 │              │  ╞══════════╤═══════════════════╡
 │              │  │          │                   │
 │              │  │─readLine()→                  │
 │              │  │          │                   │
 │              │  │◄─line────│                   │
 │              │  │                              │
 │              │  │─handle(line)────────────────→│
 │              │  │                              │
 │              │  │◄────────────────────────────│
 │              │  │                              │
 │              │  │─sleep(delayMillis)           │
 │              │  │                              │
 │              │  ╞══════════╧═══════════════════╡
 │              │  ║  [file rotated]              ║
 │              │  ╞══════════╤═══════════════════╡
 │              │  │                              │
 │              │  │─fileRotated()───────────────→│
 │              │  │                              │
 │              │  │─close()──→│                  │
 │              │  │           │                  │
 │              │  │─open()───→│                  │
 │              │  │           │                  │
 │              │  ╞═══════════╧══════════════════╡
 │              │  ║  End Loop                    ║
 │              │  ╞══════════════════════════════╡
 │              │                                 │
 │─stop()──────→│                                 │
 │              │─close()                         │
 │              │                                 │
```

---

## 6. Package Dependency Graph

### Overall Package Structure

```
                    ┌────────────────┐
                    │   java.io.*    │
                    │   java.nio.*   │
                    └────────┬───────┘
                             │
                ┌────────────┴─────────────┐
                │                          │
        ┌───────▼───────┐          ┌───────▼───────┐
        │   charset     │          │   function    │
        └───────┬───────┘          └───────┬───────┘
                │                          │
                └────────────┬─────────────┘
                             │
                    ┌────────▼─────────┐
                    │    io (core)     │
                    │  IOUtils         │
                    │  FileUtils       │
                    │  FilenameUtils   │
                    └────────┬─────────┘
                             │
        ┌────────────────────┼────────────────────┐
        │                    │                    │
    ┌───▼────┐          ┌────▼────┐          ┌───▼────┐
    │ build  │◄────────►│  file   │◄────────►│ input  │
    └───┬────┘          └────┬────┘          └───┬────┘
        │                    │                    │
        │               ┌────▼──────┐            │
        │               │filefilter │◄───────────┤
        │               └────┬──────┘            │
        │                    │                   │
        │               ┌────▼────┐              │
        └──────────────►│ output  │◄─────────────┘
                        └────┬────┘
                             │
                        ┌────▼────────┐
                        │  monitor    │
                        └─────────────┘
                             │
                        ┌────▼────────────┐
                        │ serialization   │
                        └─────────────────┘

Legend:
───── : Direct dependency
◄────►: Circular dependency (needs resolution)
```

### Circular Dependency Detail

```
     ┌─────────┐
     │  build  │
     └────┬────┘
          │
     ┌────▼────┐
     │         │
     │    ┌────▼────┐
     └───►│  input  │
          └────┬────┘
               │
          ┌────▼────┐
          │         │
          │    ┌────▼────┐
          └───►│ output  │
               └────┬────┘
                    │
               ┌────▼────┐
               │  file   │
               └────┬────┘
                    │
               ┌────▼────────┐
               │ filefilter  │
               └─────────────┘

Cycle 1: build ↔ input
Cycle 2: build ↔ output
Cycle 3: build ↔ file
Cycle 4: input ↔ output
Cycle 5: file ↔ filefilter
```

---

## 7. Complexity Heatmap

### Methods by Complexity (Visual)

```
Complexity Range Distribution:

30+ [██] doNormalize

26-29 [█] calculateRawEncoding

23-25 [███] isIPv6Address, readLine, getPrefixLength

20-22 [█] run (Tailer)

16-19 [██] calculateHttpEncoding, wildcardMatch

11-15 [█████] read, contentEquals, write, skip, copy

6-10 [█████████] 45 methods

1-5 [████████████████████████████] 2,988 methods

Legend: Each █ represents ~1 method
```

### Files by Size (LOC)

```
1000+ LOC [████] IOUtils, FileUtils, PathUtils, FilenameUtils

500-999 [███] AbstractOrigin, Tailer, XmlStreamReader, FileSystem

250-499 [█████] 15 files

100-249 [████████] 48 files

<100 [████████████████████] 200+ files
```

---

## 8. Control Flow Graph - doNormalize()

See `manual_program_analysis.md` for detailed CDG, DDG, and PDG representations.

**Summary Visualization:**

```
              ┌─────────────┐
              │   Entry     │
              └──────┬──────┘
                     │
              ┌──────▼──────┐
              │ Null Checks │ ──→ [return null]
              └──────┬──────┘
                     │
              ┌──────▼──────────┐
              │ Initialize Array│
              └──────┬──────────┘
                     │
              ┌──────▼──────────┐
              │ Fix Separators  │ (Loop 1)
              └──────┬──────────┘
                     │
              ┌──────▼──────────────┐
              │ Adjoining Slashes   │ (Loop 2)
              └──────┬──────────────┘
                     │
              ┌──────▼──────────────┐
              │ Single Period (./.) │ (Loop 3)
              └──────┬──────────────┘
                     │
              ┌──────▼──────────────┐
              │ Double Period (../) │ (Loop 4 - Nested)
              │ [MOST COMPLEX]      │
              └──────┬──────────────┘
                     │
              ┌──────▼──────────┐
              │ Final Checks    │
              └──────┬──────────┘
                     │
              ┌──────▼──────────┐
              │ Build Result    │
              └──────┬──────────┘
                     │
              ┌──────▼──────┐
              │ Return String│
              └──────────────┘
```

---

## 9. Key Observations from Visualizations

### IOUtils

- **Type**: Hub/Utility class
- **Fan-in**: Very high (40+ classes)
- **Fan-out**: Moderate (10 classes)
- **Issue**: Central bottleneck, any change affects many classes
- **Recommendation**: Split into focused utilities

### FileUtils

- **Type**: Facade/Utility class
- **Pattern**: Wrapper around IOUtils and File operations
- **Issue**: Too many responsibilities
- **Recommendation**: Split by operation type

### PathUtils

- **Type**: Modern NIO.2 adapter
- **Pattern**: Adapter/Wrapper for java.nio.file
- **Strength**: Good separation from legacy FileUtils
- **Recommendation**: Continue migration to NIO.2

### FilenameUtils

- **Type**: String manipulation utility
- **Strength**: Low coupling, focused responsibility
- **Issue**: Contains extremely complex methods
- **Recommendation**: Refactor doNormalize()

### Package Dependencies

- **Issue**: 5 circular dependencies identified
- **Impact**: Tight coupling, difficult to modularize
- **Recommendation**: Extract common interfaces

---

## 10. Tools Used for Analysis

- **Primary**: Custom Python scripts for static analysis
- **Secondary**: Manual code review
- **Visualization**: ASCII art and text-based diagrams
- **Validation**: Cross-referenced with Maven compilation

---

**Note**: For production use, consider using:

- SciTools Understand for professional visualizations
- IntelliJ IDEA's built-in dependency analyzer
- JDepend for package dependency metrics
- JArchitect for comprehensive architecture analysis

---

_Generated: October 17, 2025_  
_For: Software Reengineering Assignment 03_
