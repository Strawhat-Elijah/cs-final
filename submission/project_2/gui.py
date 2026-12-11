import tkinter as tk
from tkinter import ttk
from model import save_food, load_food
# AI assistance was used to help with design layout and padding.

def create_gui(root: tk.Tk) -> None:
    """Create the main container."""
    container = tk.Frame(root)
    container.pack(fill='both', expand=True)

    home_page(container)

def clear_page(container: tk.Frame) -> None:
    """Remove the current page."""
    for widget in container.winfo_children():
        widget.destroy()

def home_page(container: tk.Frame) -> None:
    """Display the main dashboard."""
    clear_page(container)

    dashboard = tk.Frame(container, bg='#101010')
    dashboard.pack(fill='both', expand=True)

    title = tk.Label(
        dashboard,
        text='LogIt',
        font=('Arial', 30, 'bold'),
        bg='#101010',
        fg='#F0F0F0'
    )
    title.grid(row=0, column=0, columnspan=2, pady=20)

    def create_tile(text, command, description=''):
        """Create a clickable dashboard tile."""
        tile = tk.Frame(
            dashboard,
            bg='#181818',
            highlightbackground='#303030',
            highlightthickness=1
        )

        content = tk.Frame(tile, bg='#181818')
        content.pack(expand=True)

        label = tk.Label(
            content, text=text,
            font=('Arial', 18, 'bold'),
            bg='#181818', fg='#F0F0F0'
        )
        label.pack(pady=5)

        subtitle = tk.Label(
            content, text=description,
            font=('Arial', 11),
            bg='#181818', fg='#B0B0B0'
        )

        if description:
            subtitle.pack(pady=5)

        for widget in [tile, content, label, subtitle]:
            widget.bind('<Button-1>', lambda event: command())

        return tile

    discover = create_tile(
        'Discover',
        lambda: discover_page(container),
        'Explore logged restaurants'
    )
    discover.grid(
        row=1, column=0, rowspan=2,
        sticky='nsew', padx=8, pady=8
    )

    log_food = create_tile(
        'Log Food',
        lambda: log_food_page(container)
    )
    log_food.grid(
        row=1, column=1,
        sticky='nsew', padx=8, pady=8
    )

    past_eats = create_tile(
        'Past Eats',
        lambda: past_eats_page(container)
    )
    past_eats.grid(
        row=2, column=1,
        sticky='nsew', padx=8, pady=8
    )

    dashboard.columnconfigure(0, weight=1, uniform='column')
    dashboard.columnconfigure(1, weight=1, uniform='column')

    dashboard.rowconfigure(1, weight=1)
    dashboard.rowconfigure(2, weight=1)

def page_header(container: tk.Frame, name: str) -> tk.Button:
    """Display the page title and back button."""
    clear_page(container)

    title = tk.Label(container, text=name,
                     font=('Arial', 28, 'bold'))
    title.pack(pady=10)

    back = tk.Button(
        container, text='Back',
        command=lambda: home_page(container)
    )
    back.pack(pady=5)

    return back

def log_food_page(container: tk.Frame) -> None:
    """Display the food entry form."""
    page_header(container, 'Log Food')

    form = tk.Frame(container)
    form.pack(pady=10)

    fields = ['Food', 'Restaurant', 'Location',
              'Category', 'Price', 'Rating']

    entries = {}

    for index, field in enumerate(fields):
        label = tk.Label(form, text=field + ':')
        label.grid(row=index, column=0,
                   padx=10, pady=4, sticky='e')

        entry = tk.Entry(form, width=25)
        entry.grid(row=index, column=1,
                   padx=10, pady=4)

        entries[field] = entry

    instructions = tk.Label(
        container, text='Enter a rating from 1 to 5.'
    )
    instructions.pack()

    message = tk.Label(container, text='', wraplength=350)

    save_button = tk.Button(
        container, text='Save Food',
        command=lambda: submit_food(entries, message)
    )
    save_button.pack(pady=5)

    message.pack(pady=5)

def submit_food(entries: dict, message: tk.Label) -> None:
    """Save food information and display a message."""
    try:
        save_food(
            entries['Food'].get(),
            entries['Restaurant'].get(),
            entries['Location'].get(),
            entries['Category'].get(),
            entries['Price'].get(),
            entries['Rating'].get()
        )

        message.config(
            text='Food successfully saved!',
            fg='green'
        )

        for entry in entries.values():
            entry.delete(0, tk.END)

    except (ValueError, OSError) as error:
        message.config(text=str(error), fg='red')

def show_table(container: tk.Frame,
               columns: list[str],
               records: list[tuple]) -> ttk.Treeview:
    """Display saved information in a table."""
    frame = tk.Frame(container)
    frame.pack(fill='both', expand=True, padx=10, pady=10)

    table = ttk.Treeview(
        frame, columns=columns, show='headings'
    )

    for column in columns:
        table.heading(column, text=column)
        table.column(column, width=110, anchor='center')

    for record in records:
        table.insert('', tk.END, values=record)

    scrollbar = ttk.Scrollbar(
        frame, orient='vertical', command=table.yview
    )

    horizontal = ttk.Scrollbar(
        frame, orient='horizontal', command=table.xview
    )

    table.configure(
        yscrollcommand=scrollbar.set,
        xscrollcommand=horizontal.set
    )

    scrollbar.pack(side='right', fill='y')
    horizontal.pack(side='bottom', fill='x')
    table.pack(side='left', fill='both', expand=True)

    return table

def discover_page(container: tk.Frame) -> None:
    """Display previously logged restaurants."""
    page_header(container, 'Discover')

    try:
        logs = load_food()
        restaurants = []

        for log in logs:
            restaurant = (
                log['Restaurant'],
                log['Location']
            )

            if restaurant not in restaurants:
                restaurants.append(restaurant)

        restaurants.sort()

        if not restaurants:
            tk.Label(
                container, text='No restaurants logged yet.'
            ).pack(pady=10)
            return

        tk.Label(
            container,
            text='Select a restaurant to view your past orders.'
        ).pack(pady=5)

        table = show_table(
            container,
            ['Restaurant', 'Location'],
            restaurants
        )

        def select_restaurant(event) -> None:
            """Open the selected restaurant."""
            selected = table.selection()

            if selected:
                index = table.index(selected[0])
                restaurant, location = restaurants[index]

                restaurant_page(
                    container, restaurant, location
                )

        table.bind('<<TreeviewSelect>>', select_restaurant)

    except OSError as error:
        tk.Label(container, text=str(error),
                 fg='red').pack()

def restaurant_page(container: tk.Frame,
                    restaurant: str,
                    location: str) -> None:
    """Display food previously ordered at a restaurant."""
    back = page_header(container, restaurant)

    back.config(
        command=lambda: discover_page(container)
    )

    tk.Label(container, text=location).pack(pady=5)

    try:
        logs = load_food()
        records = []

        for log in logs:
            if (log['Restaurant'] == restaurant
                    and log['Location'] == location):

                records.append((
                    log['Food'],
                    log['Category'],
                    log['Price'],
                    log['Rating']
                ))

        show_table(
            container,
            ['Food', 'Category', 'Price', 'Rating'],
            records
        )

    except OSError as error:
        tk.Label(container, text=str(error),
                 fg='red').pack()

def past_eats_page(container: tk.Frame) -> None:
    """Display all previously logged meals."""
    page_header(container, 'Past Eats')

    try:
        logs = load_food()
        records = []

        for log in logs:
            records.append((
                log['Food'],
                log['Restaurant'],
                log['Location'],
                log['Category'],
                log['Price'],
                log['Rating']
            ))

        show_table(
            container,
            ['Food', 'Restaurant', 'Location',
             'Category', 'Price', 'Rating'],
            records
        )

    except OSError as error:
        tk.Label(container, text=str(error),
                 fg='red').pack()