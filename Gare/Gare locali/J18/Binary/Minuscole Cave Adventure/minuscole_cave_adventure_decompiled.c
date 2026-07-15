#include <defs.h>


//-------------------------------------------------------------------------
// Function declarations

void *init_proc();
// int strcmp(const char *s1, const char *s2);
// ssize_t read(int fd, void *buf, size_t nbytes);
// int printf(const char *format, ...);
// int fflush(FILE *stream);
// char *fgets(char *s, int n, FILE *stream);
// unsigned int sleep(unsigned int seconds);
// char *strtok_r(char *s, const char *delim, char **save_ptr);
// int puts(const char *s);
// void exit(int status);
// int open(const char *file, int oflag, ...);
// size_t strlen(const char *s);
// ssize_t write(int fd, const void *buf, size_t n);
// int putchar(int c);
// int close(int fd);
int __cdecl sub_950(_DWORD); // weak
int sub_958(void); // weak
void sub_992();
void _x86_get_pc_thunk_bx();
// char *__usercall deregister_tm_clones@<eax>(int a1@<ebp>);
int register_tm_clones();
char *_do_global_dtors_aux();
int frame_dummy();
void _x86_get_pc_thunk_dx();
int __cdecl find_object(int, char *s1); // idb
int __cdecl take(int, int, char *s1); // idb
int __cdecl drop(int, int, char *s1); // idb
int __cdecl examine(int a1, int a2, char *a3);
int __cdecl use(int, int, char *s1); // idb
int __cdecl load(int *a1, int a2, const char *a3);
int __cdecl save(int *a1, int a2, const char *a3);
int __cdecl inventory(int a1);
void __noreturn quit();
int help();
int __cdecl go(int *a1, int a2);
int __cdecl print_banner(int a1);
int __cdecl print_exits(int a1);
int __cdecl print_objects(int *a1);
int __cdecl print_room_description(int *a1);
int __cdecl should_ignore(char *s2); // idb
int __cdecl execute(int a1, char *a2);
int __cdecl game_loop(int *a1);
int __cdecl main(int argc, const char **argv, const char **envp);
void *_x86_get_pc_thunk_ax();
int __cdecl load32_le(int a1);
int __cdecl store32_le(int a1, unsigned int a2);
int __cdecl rotl32(int a1, char a2);
int __cdecl chacha20_rounds(int *a1, int *a2);
int __cdecl chacha20_init_key(int a1, int a2);
int __cdecl chacha20_pool_byte(int a1);
int __cdecl chacha20_refill_pool(int a1);
int __cdecl crypto_chacha20_init(int a1, int a2, int a3);
int __cdecl crypto_chacha20_set_ctr(int a1, void *a2, void *a3);
unsigned int __cdecl crypto_chacha20_encrypt(int a1, _BYTE *a2, char *a3, unsigned int a4);
int (**_libc_csu_init())();
void __noreturn _stack_chk_fail_local();

//-------------------------------------------------------------------------
// Data declarations

_UNKNOWN term_proc; // weak
void *off_26B2 = (void *)0xA2E; // weak
char aThisGameCanPar[481] = "This game can parse simple commands; e.g.:\ngo north (or simply 'north' or even 'n')\ntake the fish (or simply 'take fish')\ndrop key\nexamine trunk\n...\n\nIn particular, you can use:\n'n(orth)', 'w(est)', 'e(ast)', 's(outh)' to move around\n'ex(amine)' or 'look' to examine objects\n'i(nventory)' to check the items you're carrying around\n'q(uit)' to .... guess what? To quit ;)\n'save <filename>' to save the current game into <filename>\n'load <filename>' to load a previously saved game\n"; // weak
char aYouCanTGoThere[20] = "You can't go there."; // weak
_UNKNOWN unk_2AD9; // weak
char aKey[4] = "key"; // weak
char aAKey[6] = "a key"; // weak
char aRock[5] = "rock"; // weak
char aARock[7] = "a rock"; // weak
char aFlag[5] = "flag"; // weak
char aAFlag[7] = "a flag"; // weak
int (*_frame_dummy_init_array_entry[2])() = { &frame_dummy, &_do_global_dtors_aux }; // weak
int (*_do_global_dtors_aux_fini_array_entry)() = &_do_global_dtors_aux; // weak
char *directions_2974[4] = { "north", "west", "east", "south" }; // weak
char *ignored_words_2995[10] = { "a", "an", "the", "of", "my", "this", "that", "go", "to", "at" }; // weak
int GLOBAL_OFFSET_TABLE_; // weak
int dword_4F88; // weak
int dword_4F8C; // weak
void *strcmp_ptr = &strcmp; // weak
void *read_ptr = &read; // weak
void *printf_ptr = &printf; // weak
void *fflush_ptr = &fflush; // weak
void *fgets_ptr = &fgets; // weak
void *sleep_ptr = &sleep; // weak
void *_stack_chk_fail_ptr = &_stack_chk_fail; // weak
void *strtok_r_ptr = &strtok_r; // weak
void *puts_ptr = &puts; // weak
void *exit_ptr = &exit; // weak
void *open_ptr = &open; // weak
void *strlen_ptr = &strlen; // weak
void *_libc_start_main_ptr = &_libc_start_main; // weak
void *ITM_deregisterTMCloneTable_ptr = &ITM_deregisterTMCloneTable; // weak
void *_dso_handle = &_dso_handle; // weak
int dword_5004 = 0; // weak
_UNKNOWN ex_data; // weak
char *rooms[2] =
{
  "Wooden bridge",
  "You're standing on a wooden bridge, and a stream of clear water flows beneath you. A slight breeze caresses your face.  To the north there seems to be a castle, to the west a lake."
}; // weak
char *off_5064 = "You're standing on a wooden bridge, and a stream of clear water flows beneath you. A slight breeze caresses your face.  To the north there seems to be a castle, to the west a lake."; // weak
char *(*actions)[2] = &north_aliases; // weak
char _bss_start[]; // weak
int used_load_action; // weak
// extern _UNKNOWN _cxa_finalize; weak
// extern struct _IO_FILE *stdin;
// extern struct _IO_FILE *stdout;
// extern _UNKNOWN _gmon_start__; weak


//----- (0000081C) --------------------------------------------------------
void *init_proc()
{
  void *result; // eax@1

  result = &_gmon_start__;
  if ( &_gmon_start__ )
    result = (void *)sub_958();
  return result;
}
// 958: using guessed type int sub_958(void);

//----- (00000960) --------------------------------------------------------
#error "963: positive sp value has been found (funcsize=2)"

//----- (00000992) --------------------------------------------------------
void sub_992()
{
  ;
}

//----- (000009A0) --------------------------------------------------------
void _x86_get_pc_thunk_bx()
{
  ;
}

//----- (000009B0) --------------------------------------------------------
char *__usercall deregister_tm_clones@<eax>(int a1@<ebp>)
{
  int v1; // edx@1
  int v2; // edx@1
  char *result; // eax@1
  int v4; // [sp-4h] [bp-4h]@3

  _x86_get_pc_thunk_dx();
  v2 = v1 + 17871;
  result = &_bss_start[v2 - 20356];
  if ( result != result )
  {
    result = *(char **)((char *)&ITM_deregisterTMCloneTable_ptr + v2 - 20356);
    if ( result )
    {
      v4 = a1;
      result = (char *)((int (__cdecl *)(char *))result)(&_bss_start[v2 - 20356]);
    }
  }
  return result;
}
// 9B0: could not find valid save-restore pair for ebp
// 4FD0: using guessed type void *ITM_deregisterTMCloneTable_ptr;

//----- (000009F0) --------------------------------------------------------
int register_tm_clones()
{
  _x86_get_pc_thunk_dx();
  return 0;
}
// 9F0: could not find valid save-restore pair for ebp

//----- (00000A40) --------------------------------------------------------
char *_do_global_dtors_aux()
{
  int v0; // ebp@0
  char *result; // eax@4

  if ( !_bss_start[0] )
  {
    if ( &_cxa_finalize )
      sub_950(_dso_handle);
    result = deregister_tm_clones(v0);
    _bss_start[0] = 1;
  }
  return result;
}
// 950: using guessed type int __cdecl sub_950(_DWORD);
// 5000: using guessed type void *_dso_handle;

//----- (00000A90) --------------------------------------------------------
int frame_dummy()
{
  return register_tm_clones();
}

//----- (00000A99) --------------------------------------------------------
void _x86_get_pc_thunk_dx()
{
  ;
}

//----- (00000A9D) --------------------------------------------------------
int __cdecl find_object(int a1, char *s1)
{
  int result; // eax@6
  signed int i; // [sp+8h] [bp-10h]@1

  for ( i = 0; i <= 2 && strcmp(s1, *(const char **)(a1 + 12 * i + 4)); ++i )
    ;
  if ( i == 3 )
  {
    printf("I don't understand what '%s' refers to.\n", s1);
    result = 0;
  }
  else if ( *(_DWORD *)(a1 + 4 + 12 * i + 8) != *(_DWORD *)a1 && *(_DWORD *)(a1 + 4 + 12 * i + 8) != -42 )
  {
    printf("I don't see any %s around here.\n", s1);
    result = 0;
  }
  else
  {
    result = a1 + 4 + 12 * i;
  }
  return result;
}

//----- (00000B65) --------------------------------------------------------
int __cdecl take(int a1, int a2, char *s1)
{
  int result; // eax@1

  result = find_object(a1, s1);
  if ( result )
  {
    if ( *(_DWORD *)(result + 8) == -42 )
    {
      result = puts("You already have it.");
    }
    else
    {
      *(_DWORD *)(result + 8) = -42;
      result = printf("You picked %s.\n", *(_DWORD *)(result + 4));
    }
  }
  return result;
}

//----- (00000BDB) --------------------------------------------------------
int __cdecl drop(int a1, int a2, char *s1)
{
  int result; // eax@1

  result = find_object(a1, s1);
  if ( result )
  {
    if ( *(_DWORD *)(result + 8) == -42 )
    {
      *(_DWORD *)(result + 8) = *(_DWORD *)a1;
      result = printf("You dropped %s.\n", *(_DWORD *)(result + 4));
    }
    else
    {
      result = puts("You don't have it.");
    }
  }
  return result;
}

//----- (00000C52) --------------------------------------------------------
int __cdecl examine(int a1, int a2, char *a3)
{
  void **v3; // eax@5
  int result; // eax@9
  int v5; // [sp+18h] [bp-C0h]@3
  char v6; // [sp+1Ch] [bp-BCh]@4
  int v7; // [sp+A1h] [bp-37h]@4
  int v8; // [sp+A5h] [bp-33h]@4
  unsigned __int8 v9; // [sp+A9h] [bp-2Fh]@4
  unsigned __int8 v10; // [sp+AAh] [bp-2Eh]@7
  unsigned __int8 v11; // [sp+ABh] [bp-2Dh]@7
  unsigned __int8 v12; // [sp+ACh] [bp-2Ch]@7
  int v13; // [sp+CCh] [bp-Ch]@1

  v13 = *MK_FP(__GS__, 20);
  if ( *a3 )
  {
    v5 = find_object(a1, a3);
    if ( v5 )
    {
      v7 = *(_DWORD *)(a1 + 36);
      v8 = used_load_action;
      crypto_chacha20_init((int)&v6, (int)(&off_5064)[24 * *(_DWORD *)a1], (int)&v7);
      crypto_chacha20_encrypt((int)&v6, &v9, (char *)&ex_data, 0x23u);
      v3 = *(_DWORD *)(v5 + 8) == -42 ? &off_26B2 : " (to examine something better, you should take it).\n";
      printf("It's %s%s", *(_DWORD *)(v5 + 4), v3);
      if ( v11 + v10 + v9 + v12 == 419 )
        printf("\n%s\n", &v9);
    }
  }
  else
  {
    print_room_description((int *)a1);
  }
  result = *MK_FP(__GS__, 20) ^ v13;
  if ( *MK_FP(__GS__, 20) != v13 )
    _stack_chk_fail_local();
  return result;
}
// 26B2: using guessed type void *off_26B2;
// 5064: using guessed type char *off_5064;
// 5220: using guessed type int used_load_action;

//----- (00000DC9) --------------------------------------------------------
int __cdecl use(int a1, int a2, char *s1)
{
  int result; // eax@1

  result = find_object(a1, s1);
  if ( result )
    result = printf("I don't know how to use %s.\n", *(_DWORD *)(result + 4));
  return result;
}

//----- (00000E16) --------------------------------------------------------
int __cdecl load(int *a1, int a2, const char *a3)
{
  int result; // eax@25
  int v4; // [sp+10h] [bp-38h]@9
  signed int i; // [sp+14h] [bp-34h]@9
  signed int j; // [sp+18h] [bp-30h]@18
  int fd; // [sp+1Ch] [bp-2Ch]@3
  signed int v8; // [sp+20h] [bp-28h]@19
  int buf; // [sp+24h] [bp-24h]@5
  int v10; // [sp+28h] [bp-20h]@9
  int v11[3]; // [sp+2Ch] [bp-1Ch]@10
  int v12; // [sp+38h] [bp-10h]@12
  int v13; // [sp+3Ch] [bp-Ch]@1

  v13 = *MK_FP(__GS__, 20);
  used_load_action = 1;
  if ( *a3 )
  {
    printf("Loading from: %s\n...", a3);
    fd = open(a3, 0);
    if ( fd >= 0 )
    {
      if ( read(fd, &buf, 0x18u) == 24 )
      {
        close(fd);
        if ( buf == -870790120 )
        {
          v4 = v10;
          for ( i = 0; i <= 2; ++i )
            v4 += 1982 * v11[i];
          if ( v4 == v12 )
          {
            *a1 = v10;
            if ( *a1 < 0 || *a1 > 4 )
            {
LABEL_16:
              puts("System failure.");
              exit(1);
            }
            for ( j = 0; j <= 2; ++j )
            {
              a1[3 * j + 3] = v11[j] - 1;
              v8 = a1[3 * j + 3];
              if ( (v8 < 0 || v8 > 4) && v8 != -42 )
                goto LABEL_16;
            }
            fflush(stdout);
            sleep(1u);
            puts("done.");
            print_room_description(a1);
          }
          else
          {
            sleep(5u);
            puts("Invalid digital signature. You CHEATER!!!");
          }
        }
        else
        {
          printf("The file %s does not seem a proper saved game.\n", a3);
        }
      }
      else
      {
        printf("Cannot read %s (broken savegame?).\n", a3);
        close(fd);
      }
    }
    else
    {
      printf("Cannot open %s for reading.\n", a3);
    }
  }
  else
  {
    puts("Usage: load <filename>");
  }
  result = *MK_FP(__GS__, 20) ^ v13;
  if ( *MK_FP(__GS__, 20) != v13 )
    _stack_chk_fail_local();
  return result;
}
// 5220: using guessed type int used_load_action;
// E16: using guessed type int var_1C[3];

//----- (0000106E) --------------------------------------------------------
int __cdecl save(int *a1, int a2, const char *a3)
{
  int result; // eax@11
  int v4; // [sp+18h] [bp-30h]@5
  signed int i; // [sp+1Ch] [bp-2Ch]@5
  int fd; // [sp+20h] [bp-28h]@3
  int buf; // [sp+24h] [bp-24h]@5
  int v8; // [sp+28h] [bp-20h]@5
  int v9[3]; // [sp+2Ch] [bp-1Ch]@6
  int v10; // [sp+38h] [bp-10h]@8
  int v11; // [sp+3Ch] [bp-Ch]@1

  v11 = *MK_FP(__GS__, 20);
  if ( *a3 )
  {
    printf("Saving to: %s\n", a3);
    fd = open(a3, 65, 384);
    if ( fd >= 0 )
    {
      buf = -870790120;
      v8 = *a1;
      v4 = v8;
      for ( i = 0; i <= 2; ++i )
      {
        v9[i] = a1[3 * i + 3] + 1;
        v4 += 1982 * v9[i];
      }
      v10 = v4;
      if ( write(fd, &buf, 0x18u) == 24 )
      {
        close(fd);
        printf("Preparing the archive...");
        fflush(stdout);
        sleep(1u);
        printf(" signing it...");
        fflush(stdout);
        sleep(1u);
        puts(" done!");
      }
      else
      {
        puts("Cannot save the game! :-O");
        close(fd);
      }
    }
    else
    {
      printf("Cannot open %s for writing.\n", a3);
    }
  }
  else
  {
    puts("Usage: save <filename>");
  }
  result = *MK_FP(__GS__, 20) ^ v11;
  if ( *MK_FP(__GS__, 20) != v11 )
    _stack_chk_fail_local();
  return result;
}
// 106E: using guessed type int var_1C[3];

//----- (0000123D) --------------------------------------------------------
int __cdecl inventory(int a1)
{
  const char *v1; // eax@10
  signed int v3; // [sp+4h] [bp-14h]@1
  signed int v4; // [sp+8h] [bp-10h]@1
  signed int i; // [sp+Ch] [bp-Ch]@1

  v3 = 0;
  v4 = 1;
  printf("You are carrying: ");
  for ( i = 0; i <= 2; ++i )
  {
    if ( *(_DWORD *)(a1 + 12 * i + 12) == -42 )
    {
      v3 = 1;
      if ( v4 )
        v4 = 0;
      else
        printf(", ");
      printf("%s", *(_DWORD *)(a1 + 12 * i + 8));
    }
  }
  if ( v3 )
    v1 = "\n";
  else
    v1 = "nothing.\n";
  return printf(v1);
}

//----- (00001314) --------------------------------------------------------
void __noreturn quit()
{
  _x86_get_pc_thunk_ax();
  exit(0);
}

//----- (00001331) --------------------------------------------------------
int help()
{
  const char *v0; // eax@1

  v0 = (const char *)_x86_get_pc_thunk_ax();
  return puts(&v0[(_DWORD)&aThisGameCanPar[-20356] + 15431]);
}

//----- (0000135C) --------------------------------------------------------
int __cdecl go(int *a1, int a2)
{
  int v2; // edx@1
  int v3; // edx@1
  int result; // eax@2
  char *v5; // [sp+Ch] [bp-Ch]@1

  _x86_get_pc_thunk_dx();
  v3 = v2 + 15388;
  v5 = (&(&(&rooms[-5089])[24 * *a1])[16 * v3])[16 * a2 + 8];
  if ( (signed int)v5 >= 0 )
  {
    *a1 = (int)v5;
    result = print_room_description(a1);
  }
  else
  {
    result = puts(&aYouCanTGoThere[v3 - 20356]);
  }
  return result;
}
// 5060: using guessed type char *rooms[2];

//----- (000013CF) --------------------------------------------------------
int __cdecl print_banner(int a1)
{
  int v1; // eax@3

  while ( 1 )
  {
    v1 = a1--;
    if ( !v1 )
      break;
    putchar(45);
  }
  return putchar(10);
}

//----- (00001410) --------------------------------------------------------
int __cdecl print_exits(int a1)
{
  signed int v2; // [sp+8h] [bp-10h]@1
  signed int i; // [sp+Ch] [bp-Ch]@1

  printf("Exits: ");
  v2 = 1;
  for ( i = 0; i <= 3; ++i )
  {
    if ( *(_DWORD *)(a1 + 4 * i + 8) >= 0 )
    {
      if ( v2 )
        v2 = 0;
      else
        printf(", ");
      printf("%s", directions_2974[i]);
    }
  }
  return putchar(10);
}
// 4E40: using guessed type char *directions_2974[4];

//----- (000014AD) --------------------------------------------------------
int __cdecl print_objects(int *a1)
{
  int result; // eax@2
  signed int i; // [sp+Ch] [bp-Ch]@1

  for ( i = 0; i <= 2; ++i )
  {
    result = *a1;
    if ( a1[3 * i + 3] == *a1 )
      result = printf("There is %s.\n", a1[3 * i + 2]);
  }
  return result;
}

//----- (00001520) --------------------------------------------------------
int __cdecl print_room_description(int *a1)
{
  char **v1; // ST18_4@1
  int v2; // ST1C_4@1

  v1 = &rooms[6 * *a1];
  v2 = strlen(*v1);
  print_banner(v2);
  puts(*v1);
  print_banner(v2);
  printf("%s\n\n", v1[1]);
  print_objects(a1);
  print_exits((int)v1);
  return puts("Type \"h\" or \"help\" for help.");
}
// 5060: using guessed type char *rooms[2];

//----- (000015DD) --------------------------------------------------------
int __cdecl should_ignore(char *s2)
{
  const char **i; // [sp+Ch] [bp-Ch]@1

  for ( i = (const char **)ignored_words_2995; *i; ++i )
  {
    if ( !strcmp(*i, s2) )
      return 1;
  }
  return 0;
}
// 4E60: using guessed type char *ignored_words_2995[10];

//----- (00001630) --------------------------------------------------------
int __cdecl execute(int a1, char *a2)
{
  char *i; // eax@1
  int result; // eax@18
  char *save_ptr; // [sp+10h] [bp-28h]@1
  char *s2; // [sp+14h] [bp-24h]@1
  char *v6; // [sp+18h] [bp-20h]@1
  char *(**v7)[2]; // [sp+1Ch] [bp-1Ch]@9
  unsigned int v8; // [sp+20h] [bp-18h]@9
  const char **j; // [sp+24h] [bp-14h]@10
  char *v10; // [sp+28h] [bp-10h]@2
  int v11; // [sp+2Ch] [bp-Ch]@1

  v11 = *MK_FP(__GS__, 20);
  s2 = 0;
  v6 = (char *)&unk_2AD9;
  for ( i = strtok_r(a2, " \t\r\n", &save_ptr); ; i = strtok_r(0, " \t\r\n", &save_ptr) )
  {
    v10 = i;
    if ( !i )
      break;
    if ( !should_ignore(v10) )
    {
      if ( s2 )
      {
        v6 = v10;
        break;
      }
      s2 = v10;
    }
  }
  if ( s2 )
  {
    v7 = &actions;
    v8 = 0;
    while ( v8 <= 0xC )
    {
      for ( j = (const char **)*v7; *j; ++j )
      {
        if ( !strcmp(*j, s2) )
        {
          ((void (__cdecl *)(int, char *(*)[2], char *))v7[1])(a1, v7[2], v6);
          goto LABEL_18;
        }
      }
      ++v8;
      v7 += 3;
    }
    puts("I'm sorry, I don't understand your command.");
  }
LABEL_18:
  result = *MK_FP(__GS__, 20) ^ v11;
  if ( *MK_FP(__GS__, 20) != v11 )
    _stack_chk_fail_local();
  return result;
}
// 5180: using guessed type char *(*actions)[2];

//----- (0000175F) --------------------------------------------------------
int __cdecl game_loop(int *a1)
{
  int result; // eax@4
  char s; // [sp+1Ch] [bp-80Ch]@2
  int v3; // [sp+81Ch] [bp-Ch]@1

  v3 = *MK_FP(__GS__, 20);
  print_room_description(a1);
  while ( 1 )
  {
    printf("> ");
    fflush(stdout);
    if ( !fgets(&s, 2048, stdin) )
      break;
    execute((int)a1, &s);
  }
  result = *MK_FP(__GS__, 20) ^ v3;
  if ( *MK_FP(__GS__, 20) != v3 )
    _stack_chk_fail_local();
  return result;
}

//----- (00001814) --------------------------------------------------------
int __cdecl main(int argc, const char **argv, const char **envp)
{
  char *v3; // eax@1
  int result; // eax@1
  int v5; // [sp+4h] [bp-34h]@1
  char *v6; // [sp+8h] [bp-30h]@1
  char *v7; // [sp+Ch] [bp-2Ch]@1
  int v8; // [sp+10h] [bp-28h]@1
  char *v9; // [sp+14h] [bp-24h]@1
  char *v10; // [sp+18h] [bp-20h]@1
  int v11; // [sp+1Ch] [bp-1Ch]@1
  char *v12; // [sp+20h] [bp-18h]@1
  char *v13; // [sp+24h] [bp-14h]@1
  int v14; // [sp+28h] [bp-10h]@1
  int v15; // [sp+2Ch] [bp-Ch]@1

  v3 = (char *)_x86_get_pc_thunk_ax() + 14170;
  v15 = *MK_FP(__GS__, 20);
  v5 = 0;
  v6 = &v3[(_DWORD)&aKey[-20356]];
  v7 = &v3[(_DWORD)&aAKey[-20356]];
  v8 = 3;
  v9 = &v3[(_DWORD)&aRock[-20356]];
  v10 = &v3[(_DWORD)&aARock[-20356]];
  v11 = 2;
  v12 = &v3[(_DWORD)&aFlag[-20356]];
  v13 = &v3[(_DWORD)&aAFlag[-20356]];
  v14 = 4;
  game_loop(&v5);
  result = 0;
  if ( *MK_FP(__GS__, 20) != v15 )
    _stack_chk_fail_local();
  return result;
}

//----- (000018BA) --------------------------------------------------------
void *_x86_get_pc_thunk_ax()
{
  void *retaddr; // [sp+0h] [bp+0h]@1

  return retaddr;
}

//----- (000018BE) --------------------------------------------------------
int __cdecl load32_le(int a1)
{
  _x86_get_pc_thunk_ax();
  return (*(_BYTE *)(a1 + 2) << 16) | *(_BYTE *)a1 | (*(_BYTE *)(a1 + 1) << 8) | (*(_BYTE *)(a1 + 3) << 24);
}

//----- (00001909) --------------------------------------------------------
int __cdecl store32_le(int a1, unsigned int a2)
{
  int result; // eax@1

  _x86_get_pc_thunk_ax();
  *(_BYTE *)a1 = a2;
  *(_BYTE *)(a1 + 1) = BYTE1(a2);
  *(_BYTE *)(a1 + 2) = a2 >> 16;
  result = a1 + 3;
  *(_BYTE *)(a1 + 3) = BYTE3(a2);
  return result;
}

//----- (00001953) --------------------------------------------------------
int __cdecl rotl32(int a1, char a2)
{
  _x86_get_pc_thunk_ax();
  return __ROL4__(a1, a2);
}

//----- (0000196E) --------------------------------------------------------
int __cdecl chacha20_rounds(int *a1, int *a2)
{
  int v2; // ST14_4@2
  int v3; // ST44_4@2
  int v4; // ST34_4@2
  int v5; // ST24_4@2
  int v6; // ST14_4@2
  int v7; // ST44_4@2
  int v8; // ST34_4@2
  int v9; // ST24_4@2
  int v10; // ST18_4@2
  int v11; // ST48_4@2
  int v12; // ST38_4@2
  int v13; // ST28_4@2
  int v14; // ST18_4@2
  int v15; // ST48_4@2
  int v16; // ST38_4@2
  int v17; // ST28_4@2
  int v18; // ST1C_4@2
  int v19; // ST4C_4@2
  int v20; // ST3C_4@2
  int v21; // ST2C_4@2
  int v22; // ST1C_4@2
  int v23; // ST4C_4@2
  int v24; // ST3C_4@2
  int v25; // ST2C_4@2
  int v26; // ST20_4@2
  int v27; // ST50_4@2
  int v28; // ST40_4@2
  int v29; // ST30_4@2
  int v30; // ST20_4@2
  int v31; // ST50_4@2
  int v32; // ST40_4@2
  int v33; // ST30_4@2
  int v34; // ST14_4@2
  int v35; // ST50_4@2
  int v36; // ST3C_4@2
  int v37; // ST28_4@2
  int v38; // ST18_4@2
  int v39; // ST44_4@2
  int v40; // ST40_4@2
  int v41; // ST2C_4@2
  int v42; // ST1C_4@2
  int v43; // ST48_4@2
  int v44; // ST34_4@2
  int v45; // ST30_4@2
  int v46; // ST20_4@2
  int v47; // ST4C_4@2
  int v48; // ST38_4@2
  int v49; // ST24_4@2
  int result; // eax@4
  int v51; // [sp+Ch] [bp-44h]@1
  int v52; // [sp+10h] [bp-40h]@1
  int v53; // [sp+14h] [bp-3Ch]@1
  int v54; // [sp+18h] [bp-38h]@1
  int v55; // [sp+1Ch] [bp-34h]@1
  int v56; // [sp+20h] [bp-30h]@1
  int v57; // [sp+24h] [bp-2Ch]@1
  int v58; // [sp+28h] [bp-28h]@1
  int v59; // [sp+2Ch] [bp-24h]@1
  int v60; // [sp+30h] [bp-20h]@1
  int v61; // [sp+34h] [bp-1Ch]@1
  int v62; // [sp+38h] [bp-18h]@1
  int v63; // [sp+3Ch] [bp-14h]@1
  int v64; // [sp+40h] [bp-10h]@1
  int v65; // [sp+44h] [bp-Ch]@1
  int v66; // [sp+48h] [bp-8h]@1
  unsigned int i; // [sp+4Ch] [bp-4h]@1

  _x86_get_pc_thunk_ax();
  v51 = *a2;
  v52 = *(int *)((char *)a2 + (_DWORD)(&dword_4F88 - 5089));
  v53 = *(int *)((char *)a2 + (_DWORD)(&dword_4F8C - 5089));
  v54 = *(int *)((char *)a2 + (_DWORD)(&strcmp_ptr - 5089));
  v55 = *(int *)((char *)a2 + (_DWORD)(&read_ptr - 5089));
  v56 = *(int *)((char *)a2 + (_DWORD)(&printf_ptr - 5089));
  v57 = *(int *)((char *)a2 + (_DWORD)(&fflush_ptr - 5089));
  v58 = *(int *)((char *)a2 + (_DWORD)(&fgets_ptr - 5089));
  v59 = *(int *)((char *)a2 + (_DWORD)(&sleep_ptr - 5089));
  v60 = *(int *)((char *)a2 + (_DWORD)(&_stack_chk_fail_ptr - 5089));
  v61 = *(int *)((char *)a2 + (_DWORD)(&strtok_r_ptr - 5089));
  v62 = *(int *)((char *)a2 + (_DWORD)(&puts_ptr - 5089));
  v63 = *(int *)((char *)a2 + (_DWORD)(&exit_ptr - 5089));
  v64 = *(int *)((char *)a2 + (_DWORD)(&open_ptr - 5089));
  v65 = *(int *)((char *)a2 + (_DWORD)(&strlen_ptr - 5089));
  v66 = *(int *)((char *)a2 + (_DWORD)(&_libc_start_main_ptr - 5089));
  for ( i = 0; i <= 9; ++i )
  {
    v2 = v55 + v51;
    v3 = rotl32(v2 ^ v63, 16);
    v4 = v3 + v59;
    v5 = rotl32(v4 ^ v55, 12);
    v6 = v5 + v2;
    v7 = rotl32(v6 ^ v3, 8);
    v8 = v7 + v4;
    v9 = rotl32(v8 ^ v5, 7);
    v10 = v56 + v52;
    v11 = rotl32(v10 ^ v64, 16);
    v12 = v11 + v60;
    v13 = rotl32(v12 ^ v56, 12);
    v14 = v13 + v10;
    v15 = rotl32(v14 ^ v11, 8);
    v16 = v15 + v12;
    v17 = rotl32(v16 ^ v13, 7);
    v18 = v57 + v53;
    v19 = rotl32(v18 ^ v65, 16);
    v20 = v19 + v61;
    v21 = rotl32(v20 ^ v57, 12);
    v22 = v21 + v18;
    v23 = rotl32(v22 ^ v19, 8);
    v24 = v23 + v20;
    v25 = rotl32(v24 ^ v21, 7);
    v26 = v58 + v54;
    v27 = rotl32(v26 ^ v66, 16);
    v28 = v27 + v62;
    v29 = rotl32(v28 ^ v58, 12);
    v30 = v29 + v26;
    v31 = rotl32(v30 ^ v27, 8);
    v32 = v31 + v28;
    v33 = rotl32(v32 ^ v29, 7);
    v34 = v17 + v6;
    v35 = rotl32(v34 ^ v31, 16);
    v36 = v35 + v24;
    v37 = rotl32(v36 ^ v17, 12);
    v51 = v37 + v34;
    v66 = rotl32(v51 ^ v35, 8);
    v61 = v66 + v36;
    v56 = rotl32(v61 ^ v37, 7);
    v38 = v25 + v14;
    v39 = rotl32(v38 ^ v7, 16);
    v40 = v39 + v32;
    v41 = rotl32(v40 ^ v25, 12);
    v52 = v41 + v38;
    v63 = rotl32(v52 ^ v39, 8);
    v62 = v63 + v40;
    v57 = rotl32(v62 ^ v41, 7);
    v42 = v33 + v22;
    v43 = rotl32(v42 ^ v15, 16);
    v44 = v43 + v8;
    v45 = rotl32(v44 ^ v33, 12);
    v53 = v45 + v42;
    v64 = rotl32(v53 ^ v43, 8);
    v59 = v64 + v44;
    v58 = rotl32(v59 ^ v45, 7);
    v46 = v9 + v30;
    v47 = rotl32(v46 ^ v23, 16);
    v48 = v47 + v16;
    v49 = rotl32(v48 ^ v9, 12);
    v54 = v49 + v46;
    v65 = rotl32(v54 ^ v47, 8);
    v60 = v65 + v48;
    v55 = rotl32(v60 ^ v49, 7);
  }
  *a1 = v51;
  *(int *)((char *)a1 + (_DWORD)(&dword_4F88 - 5089)) = v52;
  *(int *)((char *)a1 + (_DWORD)(&dword_4F8C - 5089)) = v53;
  *(int *)((char *)a1 + (_DWORD)(&strcmp_ptr - 5089)) = v54;
  *(int *)((char *)a1 + (_DWORD)(&read_ptr - 5089)) = v55;
  *(int *)((char *)a1 + (_DWORD)(&printf_ptr - 5089)) = v56;
  *(int *)((char *)a1 + (_DWORD)(&fflush_ptr - 5089)) = v57;
  *(int *)((char *)a1 + (_DWORD)(&fgets_ptr - 5089)) = v58;
  *(int *)((char *)a1 + (_DWORD)(&sleep_ptr - 5089)) = v59;
  *(int *)((char *)a1 + (_DWORD)(&_stack_chk_fail_ptr - 5089)) = v60;
  *(int *)((char *)a1 + (_DWORD)(&strtok_r_ptr - 5089)) = v61;
  *(int *)((char *)a1 + (_DWORD)(&puts_ptr - 5089)) = v62;
  *(int *)((char *)a1 + (_DWORD)(&exit_ptr - 5089)) = v63;
  *(int *)((char *)a1 + (_DWORD)(&open_ptr - 5089)) = v64;
  *(int *)((char *)a1 + (_DWORD)(&strlen_ptr - 5089)) = v65;
  result = v66;
  *(int *)((char *)a1 + (_DWORD)(&_libc_start_main_ptr - 5089)) = v66;
  return result;
}
// 4F88: using guessed type int dword_4F88;
// 4F8C: using guessed type int dword_4F8C;
// 4F90: using guessed type void *strcmp_ptr;
// 4F94: using guessed type void *read_ptr;
// 4F98: using guessed type void *printf_ptr;
// 4F9C: using guessed type void *fflush_ptr;
// 4FA0: using guessed type void *fgets_ptr;
// 4FA4: using guessed type void *sleep_ptr;
// 4FA8: using guessed type void *_stack_chk_fail_ptr;
// 4FAC: using guessed type void *strtok_r_ptr;
// 4FB0: using guessed type void *puts_ptr;
// 4FB4: using guessed type void *exit_ptr;
// 4FB8: using guessed type void *open_ptr;
// 4FBC: using guessed type void *strlen_ptr;
// 4FC0: using guessed type void *_libc_start_main_ptr;

//----- (00001E57) --------------------------------------------------------
int __cdecl chacha20_init_key(int a1, int a2)
{
  int v2; // edx@1
  int result; // eax@1
  int v4; // edx@2
  unsigned int i; // [sp+Ch] [bp-8h]@1

  *(_DWORD *)a1 = load32_le((int)"expa");
  *(_DWORD *)(a1 + 4) = load32_le((int)"nd 3");
  *(_DWORD *)(a1 + 8) = load32_le((int)"2-by");
  v2 = load32_le((int)"te k");
  result = a1;
  *(_DWORD *)(a1 + 12) = v2;
  for ( i = 0; i <= 7; ++i )
  {
    v4 = load32_le(4 * i + a2);
    result = a1;
    *(_DWORD *)(a1 + 4 * (i + 4)) = v4;
  }
  return result;
}

//----- (00001F03) --------------------------------------------------------
int __cdecl chacha20_pool_byte(int a1)
{
  unsigned int v1; // ST0C_4@1
  int v2; // ecx@1

  _x86_get_pc_thunk_ax();
  v1 = *(_DWORD *)(a1 + 4 * ((*(unsigned int *)((char *)&dword_5004 + a1 - 20356) >> 2) + 16));
  v2 = 8 * (*(int *)((char *)&dword_5004 + a1 - 20356) & 3);
  *(int *)((char *)&dword_5004 + a1 - 20356) += (int)&GLOBAL_OFFSET_TABLE_ - 20355;
  return (unsigned __int8)(v1 >> v2);
}
// 4F84: using guessed type int GLOBAL_OFFSET_TABLE_;
// 5004: using guessed type int dword_5004;

//----- (00001F63) --------------------------------------------------------
int __cdecl chacha20_refill_pool(int a1)
{
  int result; // eax@4
  unsigned int i; // [sp+Ch] [bp-4h]@1

  _x86_get_pc_thunk_ax();
  chacha20_rounds((int *)(a1 + 64), (int *)a1);
  for ( i = 0; i <= 0xF; ++i )
    *(_DWORD *)(a1 + 4 * (i + 16)) += *(_DWORD *)(a1 + 4 * i);
  *(int *)((char *)&dword_5004 + a1 - 20356) = 0;
  *(void **)((char *)&exit_ptr + a1 - 20356) = *(char **)((char *)&exit_ptr + a1 - 20356)
                                             + (_DWORD)&GLOBAL_OFFSET_TABLE_
                                             - 20355;
  result = *(int *)((char *)&exit_ptr + a1 - 20356);
  if ( !result )
  {
    result = a1;
    *(void **)((char *)&open_ptr + a1 - 20356) = *(char **)((char *)&open_ptr + a1 - 20356)
                                               + (_DWORD)&GLOBAL_OFFSET_TABLE_
                                               - 20355;
  }
  return result;
}
// 4F84: using guessed type int GLOBAL_OFFSET_TABLE_;
// 4FB4: using guessed type void *exit_ptr;
// 4FB8: using guessed type void *open_ptr;
// 5004: using guessed type int dword_5004;

//----- (00001FF4) --------------------------------------------------------
int __cdecl crypto_chacha20_init(int a1, int a2, int a3)
{
  void *v3; // edx@1
  int result; // eax@1

  _x86_get_pc_thunk_ax();
  chacha20_init_key(a1, a2);
  crypto_chacha20_set_ctr(a1, 0, 0);
  *(void **)((char *)&strlen_ptr + a1 - 20356) = (void *)load32_le(a3);
  v3 = (void *)load32_le(a3 + 4);
  result = a1;
  *(void **)((char *)&_libc_start_main_ptr + a1 - 20356) = v3;
  return result;
}
// 4FBC: using guessed type void *strlen_ptr;
// 4FC0: using guessed type void *_libc_start_main_ptr;

//----- (00002057) --------------------------------------------------------
int __cdecl crypto_chacha20_set_ctr(int a1, void *a2, void *a3)
{
  int result; // eax@1

  _x86_get_pc_thunk_ax();
  *(void **)((char *)&exit_ptr + a1 - 20356) = a2;
  *(void **)((char *)&open_ptr + a1 - 20356) = a3;
  result = a1;
  *(int *)((char *)&dword_5004 + a1 - 20356) = 64;
  return result;
}
// 4FB4: using guessed type void *exit_ptr;
// 4FB8: using guessed type void *open_ptr;
// 5004: using guessed type int dword_5004;

//----- (000020A7) --------------------------------------------------------
unsigned int __cdecl crypto_chacha20_encrypt(int a1, _BYTE *a2, char *a3, unsigned int a4)
{
  int v4; // ST24_4@10
  unsigned int result; // eax@26
  char v6; // [sp+1h] [bp-1Fh]@2
  char v7; // [sp+2h] [bp-1Eh]@23
  char v8; // [sp+3h] [bp-1Dh]@2
  unsigned int i; // [sp+4h] [bp-1Ch]@7
  unsigned int j; // [sp+8h] [bp-18h]@9
  unsigned int k; // [sp+Ch] [bp-14h]@13
  unsigned int l; // [sp+10h] [bp-10h]@20
  unsigned int v13; // [sp+14h] [bp-Ch]@7

  _x86_get_pc_thunk_ax();
  while ( *(int *)((char *)&dword_5004 + a1 - 20356) & 0x3F && a4 )
  {
    v8 = chacha20_pool_byte(a1);
    v6 = 0;
    if ( a3 )
      v6 = *a3++;
    *a2 = v6 ^ v8;
    --a4;
    ++a2;
  }
  v13 = a4 >> 6;
  for ( i = 0; i < v13; ++i )
  {
    chacha20_refill_pool(a1);
    if ( a3 )
    {
      for ( j = 0; j <= 0xF; ++j )
      {
        v4 = load32_le((int)a3);
        store32_le((int)&a2[4 * j], v4 ^ *(_DWORD *)(a1 + 4 * (j + 16)));
        a3 += 4;
      }
    }
    else
    {
      for ( k = 0; k <= 0xF; ++k )
        store32_le((int)&a2[4 * k], *(_DWORD *)(a1 + 4 * (k + 16)));
    }
    a2 += 64;
    if ( v13 )
      *(int *)((char *)&dword_5004 + a1 - 20356) = 64;
  }
  for ( l = 0; ; ++l )
  {
    result = l;
    if ( l >= (a4 & 0x3F) )
      break;
    if ( *(int *)((char *)&dword_5004 + a1 - 20356) == 64 )
      chacha20_refill_pool(a1);
    v7 = 0;
    if ( a3 )
      v7 = *a3++;
    *a2++ = v7 ^ chacha20_pool_byte(a1);
  }
  return result;
}
// 5004: using guessed type int dword_5004;

//----- (00002250) --------------------------------------------------------
int (**_libc_csu_init())()
{
  int (**result)(); // eax@1
  signed int v1; // esi@1
  int v2; // edi@2

  init_proc();
  result = _frame_dummy_init_array_entry;
  v1 = &_do_global_dtors_aux_fini_array_entry - _frame_dummy_init_array_entry;
  if ( v1 )
  {
    v2 = 0;
    do
      result = (int (**)())_frame_dummy_init_array_entry[v2++]();
    while ( v1 != v2 );
  }
  return result;
}
// 4E38: using guessed type int (*_frame_dummy_init_array_entry[2])();
// 4E3C: using guessed type int (*_do_global_dtors_aux_fini_array_entry)();

//----- (000022C0) --------------------------------------------------------
void __noreturn _stack_chk_fail_local()
{
  JUMPOUT(term_proc);
}

#error "There were 1 decompilation failure(s) on 41 function(s)"
