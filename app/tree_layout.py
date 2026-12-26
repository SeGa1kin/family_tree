import json
import graphviz

CARD_W = 180
CARD_H = 80
GAP = 40
ROW_H = 130
DPI = 72           # 1 дюйм


def read_links(people, marriages):
    """
    pairs - {(id1, id2): 'married' или 'partner'}
    kids  - {(id родителей): [id детей]}
    """
    ids = set()
    for p in people:
        ids.add(p[0])

    pairs = {}
    for husband, wife, active in marriages:
        if husband in ids and wife in ids:
            key = (min(husband, wife), max(husband, wife))
            if active == 1:
                pairs[key] = 'married'
            else:
                pairs[key] = 'partner'

    kids = {}
    for p in people:
        person, father, mother = p[0], p[3], p[4]
        parents = []
        if father in ids:
            parents.append(father)
        if mother in ids:
            parents.append(mother)
        if not parents:
            continue
        key = tuple(sorted(parents))
        if key not in kids:
            kids[key] = []
        kids[key].append(person)
    return pairs, kids

def left_right(pairs):
    has_right = set()
    has_left = set()
    result = []
    for a, b in pairs:
        if a not in has_right and b not in has_left:
            left, right = a, b
        else:
            left, right = b, a
        has_right.add(left)
        has_left.add(right)
        result.append((left, right))
    return result


def make_groups(pairs):
    """Супругов собираем в ряды: [левый, правый] или [партнёр, человек, партнёр]."""
    groups = []
    for left, right in left_right(pairs):
        added = False
        for group in groups:
            if group[-1] == left:          # дописываем справа
                group.append(right)
                added = True
                break
            if group[0] == right:          # дописываем слева
                group.insert(0, left)
                added = True
                break
        if not added:
            groups.append([left, right])
    return groups

def point_name(a, b):
    """Имя невидимой точки между партнёрами."""
    return 'u' + str(min(a, b)) + '_' + str(max(a, b))
def layout_tree(people, marriages):
    pairs, kids = read_links(people, marriages)

    g = graphviz.Digraph()
    g.attr(rankdir='TB', newrank='true',
           nodesep=str(GAP / DPI), ranksep=str(ROW_H / DPI))
    g.attr('node', shape='box', fixedsize='true',
           width=str(CARD_W / DPI), height=str(CARD_H / DPI))

    for p in people:
        g.node(str(p[0]))

    # каждая семья — кластер: партнёр точка человек точка партнёр
    number = 0
    for group in make_groups(pairs):
        with g.subgraph(name='cluster_' + str(number)) as box:
            box.attr(rank='same', style='invis')
            for i in range(len(group) - 1):
                left = group[i]
                right = group[i + 1]
                point = point_name(left, right)
                box.node(point, shape='point', width='0.01')
                box.edge(str(left), point)
                box.edge(point, str(right))
        number = number + 1

    for parents, children in kids.items():
        if len(parents) == 2:
            parent_point = point_name(parents[0], parents[1])
        else:
            parent_point = str(parents[0])

        for child in children:
            g.edge(parent_point, str(child))


    data = json.loads(g.pipe(format='json'))
    #g.render('my_debug_tree', format='png', view=True)

    positions = {}
    for node in data['objects']:
        if node['name'].isdigit():
            x, y = node['pos'].split(',')
            positions[int(node['name'])] = (float(x), -float(y))

    return positions, tree_lines(pairs, kids, positions)

def tree_lines(pairs, kids, positions):
    """Список линий вид начало конец"""
    lines = []

    # между партнёрами
    for (a, b), kind in pairs.items():
        lines.append((kind, positions[a], positions[b]))

    # От родителя к ребенку
    for parents, children in kids.items():
        if len(parents) == 2:
            a, b = parents
            x1, y1 = positions[a]
            x2, y2 = positions[b]
            start = ((x1 + x2) / 2, y1)
        else:
            start = positions[parents[0]]

        for child in children:
            lines.append(('child', start, positions[child]))

    return lines