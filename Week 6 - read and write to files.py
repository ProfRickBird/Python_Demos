def add_client(fname):
    # get input
    client_name = input('\nEnter client name: ')
    
    # open the file -- 'a' to "append", 'w' to "overWrite"
    output_file = open( fname, 'a')
    
    # write to the file
    output_file.write( client_name + '\n')  # \n to drop to next line
    
    # close the file
    output_file.close()    

def remove_client(fname):
    # get client name to remove
    client_to_remove = input('\nEnter name to remove: ')
    
    # read all clients
    in_file = open( fname, 'r')    # 'r' to read
    clients = []
    for line in in_file:
        name = line[:-1]  # slice off the last character
        clients.append(name)
    in_file.close()
    
    # remove the client
    if client_to_remove in clients:
        clients.remove(client_to_remove)
        print( '\n' + client_to_remove + ' was removed.' )
    else:
        print('\n' + client_to_remove + ' was not found.' )
        return       # end the method
    
    # write all clients back to the file
    out_file = open( fname, 'w' )  # overwrite the old file!!!!
    for name in clients:
        out_file.write( name + '\n' )
    out_file.close()

def show_clients(fname):
    try:
        # open the file
        input_file = open( fname, 'r' )  # 'r' to read the file
        
        # read the data
        clients = []
        
        for line in input_file:
            name = line[:-1]   # slice off the '\n' on the line
            clients.append(name)
        
        # close the file
        input_file.close()
        
        # show the client list
        print('\nClient List:')
        for clt in clients:
            print( '\t' + clt )
    except FileNotFoundError:
        print('\nNo clients found.')
    except Exception:
        print('\nError reading data. Contact customer support.')

# methods at the top
file_name = 'clients.txt'

while True:
    # show menu
    print('\nMenu\n')
    print('1) Add client to file')
    print('2) Remove client from file')
    print('3) Show all clients')
    print('4) Exit')
    
    # get choice
    choice = int( input('\nEnter your choice: ') )
    
    # run code based on the user's choice
    if choice == 1:
        add_client(file_name)
    elif choice == 2:
        remove_client(file_name)
    elif choice == 3:
        show_clients(file_name)
    elif choice == 4:
        print('\nGoodbye!')
        break          # break out of the infinite loop
    else:
        print('\nError. Please select from the menu.')