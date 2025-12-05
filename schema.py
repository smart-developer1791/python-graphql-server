# Pure GraphQL schema using graphql-core
# -----------------------------------------------
from datetime import datetime
from graphql import (
    GraphQLSchema,
    GraphQLObjectType,
    GraphQLField,
    GraphQLArgument,
    GraphQLString,
    GraphQLList,
    GraphQLNonNull,
    GraphQLID,
)
from data import USERS  # In-memory user mock data

# --------------------------
# User GraphQL Type
# Represents a single user object
# --------------------------
UserType = GraphQLObjectType(
    name="User",
    fields=lambda: {
        "id": GraphQLField(GraphQLNonNull(GraphQLID)),
        "name": GraphQLField(GraphQLNonNull(GraphQLString)),
        "email": GraphQLField(GraphQLNonNull(GraphQLString)),
    },
)

# --------------------------
# Message GraphQL Type
# Represents a message object returned by sendMessage mutation
# --------------------------
MessageType = GraphQLObjectType(
    name="Message",
    fields=lambda: {
        "message": GraphQLField(GraphQLNonNull(GraphQLString)),
        "timestamp": GraphQLField(GraphQLNonNull(GraphQLString)),
    },
)

# --------------------------
# Query Root
# Defines read-only queries for the API
# --------------------------
QueryType = GraphQLObjectType(
    name="Query",
    fields=lambda: {
        "hello": GraphQLField(
            GraphQLNonNull(GraphQLString),
            resolve=lambda *_: "Hello from Python GraphQL!",
        ),
        "users": GraphQLField(
            GraphQLNonNull(GraphQLList(GraphQLNonNull(UserType))),
            resolve=lambda *_: USERS,
        ),
        "user": GraphQLField(
            UserType,
            args={"id": GraphQLArgument(GraphQLNonNull(GraphQLID))},
            resolve=lambda _root, _info, id: next(
                (u for u in USERS if str(u["id"]) == str(id)), None
            ),
        ),
    },
)

# --------------------------
# Mutation Root
# Defines write operations (mutations) for the API
# --------------------------
MutationType = GraphQLObjectType(
    name="Mutation",
    fields=lambda: {
        "sendMessage": GraphQLField(
            MessageType,
            args={"message": GraphQLArgument(GraphQLNonNull(GraphQLString))},
            resolve=lambda _root, _info, message: {
                "message": message,
                "timestamp": datetime.utcnow().isoformat(),
            },
        )
    },
)

# --------------------------
# GraphQL Schema
# Combines Query and Mutation types
# --------------------------
schema = GraphQLSchema(query=QueryType, mutation=MutationType)
