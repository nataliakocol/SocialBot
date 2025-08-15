def main():
    dataset = 'lastfm'
    users, ids = createNetwork(dataset)
    detectSocialBots(dataset, users, ids)

def createNetwork(file):
    edges = open(file+'.edges')
    lines = edges.readlines()

    users = {}
    ids = []
    # users = {(followers, followee)}

    counter = 0
    for line in lines:
        u_id = line.split(' ')[0]
        u_f = str(int(line.split(' ')[1])) # str(int) - aby wyeliminować '\n' z wartości
        ids.append(u_id)
        if users.get(u_id) != None:
            ul = list(users[u_id])
            ul[0] += 1
            users[u_id] = tuple(ul)

            if users.get(u_f) != None:
                uf = list(users[u_f])
                uf[1] += 1
                users[u_f] = tuple(uf)
            else:
                users[u_f] = (0, 0)
                uf = list(users[u_f])
                uf[1] += 1
                users[u_f] = tuple(uf)

        else:
            users[u_id] = (0, 0)

    return users, ids

def detectSocialBots(file, users, ids):
    edges = open(file+'.nodes')
    lines = edges.readlines()

    counter = 0
    for line in lines:
        _id = line.split('	')[0]
        name = line.split('	')[1]
        if (users.get(str(_id))[0] - (users.get(str(_id))[1]/0.5)) < 0:
            print(_id, name)

if __name__ == "__main__":
    main()