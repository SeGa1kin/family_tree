
def get_partners(connection, family_id, person_id):
    """(ID, Имя, Фамилия, HUSBAND_ID, WIFE_ID)."""
    cursor = connection.cursor()
    cursor.execute("""
        SELECT P.PERSON_ID, P.FIRST_NAME, P.LAST_NAME, M.HUSBAND_ID, M.WIFE_ID
        FROM MARRIAGE M
        JOIN PERSON P ON P.PERSON_ID = CASE WHEN M.HUSBAND_ID = ? THEN M.WIFE_ID ELSE M.HUSBAND_ID END
        WHERE M.HUSBAND_ID = ? OR M.WIFE_ID = ?""", (person_id, person_id, person_id))
    result = cursor.fetchall()
    cursor.close()
    return result

def add_partner(connection, family_id, person_id, gender, active=0):
    cursor = connection.cursor()
    cursor.execute( "INSERT INTO PERSON (FAMILIES_ID, FIRST_NAME, GENDER, IS_LIVING) VALUES (?, ?, ?, ?) RETURNING PERSON_ID",
        (family_id, 'Партнёр', 'U', 1)
    )
    partner_id = cursor.fetchone()[0]
    if gender == 'F':
        husband = partner_id
        wife = person_id
    else:
        husband = person_id
        wife = partner_id
    cursor.execute("INSERT INTO MARRIAGE (HUSBAND_ID, WIFE_ID, IS_ACTIVE) VALUES (?, ?, ?)",
        (husband, wife, active)
    )
    connection.commit()
    cursor.close()
    return partner_id
    
