''''''

from helperFunctions import update_array, forward_difference, backward_difference, centred_difference

def FBA(u_old, h_old, delta_ratio, g, H):
    '''
    Uses the FBA forward-backward scheme to move u_old and h_old one time step forward in time
    Inputs:
        u_old (array): the vector of velocities with u[j] corresponding to u(x_{j+1/2})
        h_old (array): the vector of height deviations
        delta_ratio (float): the ratio of dt to dx
        g (float): gravitational field strength
        H (float): mean fluid depth
    Returns:
        u_new (array): the vector of velocities at the next time-step 
                        with u[j] corresponding to u(x_{j+1/2})
        h_new (array): the vector of height deviations at the next time-step
        '''

    h_new = update_array(h_old, delta_ratio, H/2, centred_difference(u_old))
    u_new = update_array(u_old, delta_ratio, g/2, centred_difference(h_new))

    return u_new, h_new  

def FBC(u_old, h_old, delta_ratio, g, H):
    '''
    Uses the FBC forward-backward scheme to move u_old and h_old one time step forward in time
        Inputs:
            u_old (array): the vector of velocities with u[j] corresponding to u(x_{j+1/2})
            h_old (array): the vector of height deviations
            delta_ratio (float): the ratio of dt to dx
            g (float): gravitational field strength
            H (float): mean fluid depth
        Returns:
            u_new (array): the vector of velocities at the next time-step 
                            with u[j] corresponding to u(x_{j+1/2})
            h_new (array): the vector of height deviations at the next time-step
            '''

    h_new = update_array(h_old, delta_ratio, H, backward_difference(u_old))
    u_new = update_array(u_old, delta_ratio, g, forward_difference(h_new))

    return u_new, h_new

