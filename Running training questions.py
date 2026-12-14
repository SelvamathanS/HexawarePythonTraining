g_var = "Initial"

def manage_variables():
  l_var = "Initial Local Value"
  print("Inside function (before):")
  print("Global variable:", g_var)
  print("Local variable:", l_var)

  global g_var
  g_var = "Modified"

manage_variables()
print("\nOutside function (after):")
print("Global variable:", g_var)
